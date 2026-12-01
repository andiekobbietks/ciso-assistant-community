#!/usr/bin/env python3
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any
from jsonschema import Draft202012Validator, FormatChecker

BASE = Path(__file__).resolve().parent
SCHEMAS = {
    "manifest": BASE / "schemas/evidence-manifest.schema.json",
    "finding": BASE / "schemas/finding.schema.json",
}

def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)

def validate_schema(document: Any, schema_path: Path, label: str) -> list[str]:
    schema = load_json(schema_path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [
        f"{label}: {error.json_path}: {error.message}"
        for error in sorted(
            validator.iter_errors(document),
            key=lambda error: list(map(str, error.absolute_path)),
        )
    ]

def safe_evidence_path(root: Path, relative: str) -> Path:
    candidate = PurePosixPath(relative)
    windows_candidate = PureWindowsPath(relative)
    if (
        candidate.is_absolute()
        or windows_candidate.is_absolute()
        or bool(windows_candidate.drive)
        or "\\" in relative
        or not candidate.parts
        or any(part in ("", ".", "..") for part in candidate.parts)
    ):
        raise ValueError(f"unsafe evidence path: {relative!r}")

    resolved_root = root.resolve(strict=True)
    current = root
    for part in candidate.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"evidence path must not contain symlinks: {relative}")

    resolved = current.resolve(strict=True)
    if not resolved.is_relative_to(resolved_root) or not resolved.is_file():
        raise ValueError(f"evidence path escapes bundle root or is not a file: {relative}")
    return resolved

def validate_bundle(root: Path, manifest_path: Path, findings_dir: Path) -> list[str]:
    errors: list[str] = []
    manifest = load_json(manifest_path)
    errors.extend(validate_schema(manifest, SCHEMAS["manifest"], str(manifest_path)))
    if errors:
        return errors

    evidence_by_id: dict[str, dict[str, Any]] = {}
    for item in manifest["evidence"]:
        if item["id"] in evidence_by_id:
            errors.append(f"duplicate evidence id: {item['id']}")
            continue
        evidence_by_id[item["id"]] = item
        try:
            evidence_path = safe_evidence_path(root, item["path"])
            digest = hashlib.sha256(evidence_path.read_bytes()).hexdigest()
            if digest.lower() != item["sha256"].lower():
                errors.append(
                    f"evidence digest mismatch for {item['id']}: "
                    f"expected {item['sha256']}, got {digest}"
                )
        except (OSError, ValueError) as exc:
            errors.append(f"evidence {item['id']}: {exc}")

    if not findings_dir.exists() or not findings_dir.is_dir():
        errors.append(f"findings directory does not exist: {findings_dir}")
        return errors
    finding_files = sorted(findings_dir.glob("*.json"))
    if not finding_files:
        errors.append(f"no finding JSON files found in {findings_dir}")
    for path in finding_files:
        try:
            finding = load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
            continue
        finding_errors = validate_schema(finding, SCHEMAS["finding"], str(path))
        errors.extend(finding_errors)
        if not finding_errors:
            for evidence_ref in finding["evidence_refs"]:
                if evidence_ref not in evidence_by_id:
                    errors.append(f"{path}: unknown evidence reference {evidence_ref!r}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=BASE)
    parser.add_argument("--manifest", type=Path, default=Path("examples/evidence-manifest.json"))
    parser.add_argument("--findings", type=Path, default=Path("examples/findings"))
    args = parser.parse_args()
    root = args.root.resolve()
    manifest = args.manifest if args.manifest.is_absolute() else root / args.manifest
    findings = args.findings if args.findings.is_absolute() else root / args.findings
    try:
        errors = validate_bundle(root, manifest, findings)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: unable to read assurance bundle: {exc}", file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: manifest, finding contracts, evidence references and SHA-256 digests are valid.")
    print("Scope is limited to the supplied bundle; this does not assess application security.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
