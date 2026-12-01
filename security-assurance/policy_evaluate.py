#!/usr/bin/env python3
"""Evaluate normalised findings against an explicit, versioned policy."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

BASE = Path(__file__).resolve().parent
SCHEMA = BASE / "schemas/policy.schema.json"
RANK = {"critical": 5, "high": 4, "medium": 3, "low": 2, "informational": 1}
DEFAULT_EXCLUDED = {"accepted_risk", "false_positive", "fixed", "not_affected", "informational"}

def load_json(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)

def evaluate(findings: list[dict], policy: dict) -> dict:
    blocked = set(policy["block_at_or_above"])
    if not blocked:
        threshold = None
    else:
        threshold = min(RANK[level] for level in blocked)
    excluded = set(policy.get("excluded_statuses", DEFAULT_EXCLUDED))
    decisions = []
    for finding in findings:
        status = finding.get("status")
        severity = finding.get("severity")
        if status in excluded:
            outcome, reason = "PASS", f"status '{status}' is excluded by policy"
        elif severity == "unknown" or severity not in RANK:
            outcome = "FAIL" if policy["unknown_severity"] == "fail" else "INCONCLUSIVE"
            reason = "severity is unknown or unsupported"
        elif threshold is not None and RANK[severity] >= threshold:
            outcome, reason = "FAIL", f"severity '{severity}' meets the blocking threshold"
        else:
            outcome, reason = "PASS", f"severity '{severity}' is below the blocking threshold"
        decisions.append({"finding_id": finding.get("id", "<missing-id>"), "outcome": outcome, "reason": reason})
    outcomes = {item["outcome"] for item in decisions}
    overall = "FAIL" if "FAIL" in outcomes else "INCONCLUSIVE" if "INCONCLUSIVE" in outcomes else "PASS"
    return {"policy_id": policy["policy_id"], "decision": overall, "findings_evaluated": len(decisions), "results": decisions}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, default=BASE / "policies/proposed-baseline.json")
    parser.add_argument("--findings", type=Path, default=BASE / "examples/findings")
    args = parser.parse_args()
    try:
        policy = load_json(args.policy)
        schema = load_json(SCHEMA)
        Draft202012Validator.check_schema(schema)
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(policy))
        if errors:
            for error in errors:
                print(f"POLICY INVALID: {error.json_path}: {error.message}", file=sys.stderr)
            return 2
        paths = sorted(args.findings.glob("*.json"))
        if not paths:
            print("INCONCLUSIVE: no finding JSON files supplied", file=sys.stderr)
            return 3
        findings = [load_json(path) for path in paths]
        result = evaluate(findings, policy)
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"ERROR: unable to evaluate policy: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 3}[result["decision"]]

if __name__ == "__main__":
    raise SystemExit(main())
