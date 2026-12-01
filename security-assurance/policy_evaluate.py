#!/usr/bin/env python3
"""Evaluate validated, normalised findings against an explicit policy."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

BASE = Path(__file__).resolve().parent
POLICY_SCHEMA = BASE / "schemas/policy.schema.json"
FINDING_SCHEMA = BASE / "schemas/finding.schema.json"
RANK = {"critical": 5, "high": 4, "medium": 3, "low": 2, "informational": 1}
DEFAULT_EXCLUDED = {"false_positive", "fixed", "not_affected", "informational"}

def load_json(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)

def evaluate(findings: list[dict], policy: dict) -> dict:
    blocked = set(policy["block_at_or_above"])
    threshold = min(RANK[level] for level in blocked)
    excluded = set(policy.get("excluded_statuses", DEFAULT_EXCLUDED))
    decisions = []
    for finding in findings:
        status = finding["status"]
        severity = finding["severity"]
        if status == "accepted_risk":
            if finding.get("exception_ref"):
                outcome, reason = "PASS", "accepted risk has an exception reference"
            else:
                outcome, reason = "INCONCLUSIVE", "accepted risk has no exception reference"
        elif status in excluded:
            outcome, reason = "PASS", f"status '{status}' is excluded by policy"
        elif severity == "unknown" or severity not in RANK:
            outcome = "FAIL" if policy["unknown_severity"] == "fail" else "INCONCLUSIVE"
            reason = "severity is unknown or unsupported"
        elif RANK[severity] >= threshold:
            outcome, reason = "FAIL", f"severity '{severity}' meets the blocking threshold"
        else:
            outcome, reason = "PASS", f"severity '{severity}' is below the blocking threshold"
        decisions.append({"finding_id": finding["id"], "outcome": outcome, "reason": reason})
    outcomes = {item["outcome"] for item in decisions}
    overall = "INCONCLUSIVE" if not decisions else (
        "FAIL" if "FAIL" in outcomes else "INCONCLUSIVE" if "INCONCLUSIVE" in outcomes else "PASS"
    )
    return {
        "policy_id": policy["policy_id"],
        "decision": overall,
        "findings_evaluated": len(decisions),
        "results": decisions,
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, default=BASE / "policies/proposed-baseline.json")
    parser.add_argument("--findings", type=Path, default=BASE / "examples/findings")
    args = parser.parse_args()
    try:
        policy = load_json(args.policy)
        policy_schema = load_json(POLICY_SCHEMA)
        finding_schema = load_json(FINDING_SCHEMA)
        Draft202012Validator.check_schema(policy_schema)
        Draft202012Validator.check_schema(finding_schema)
        errors = list(Draft202012Validator(policy_schema).iter_errors(policy))
        if errors:
            for error in errors:
                print(f"POLICY INVALID: {error.json_path}: {error.message}", file=sys.stderr)
            return 2
        paths = sorted(args.findings.glob("*.json"))
        if not paths:
            print("INCONCLUSIVE: no finding JSON files supplied", file=sys.stderr)
            return 3
        finding_validator = Draft202012Validator(finding_schema, format_checker=FormatChecker())
        findings = []
        for path in paths:
            finding = load_json(path)
            finding_errors = list(finding_validator.iter_errors(finding))
            if finding_errors:
                for error in finding_errors:
                    print(f"FINDING INVALID ({path}): {error.json_path}: {error.message}", file=sys.stderr)
                return 2
            findings.append(finding)
        result = evaluate(findings, policy)
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"ERROR: unable to evaluate policy: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 3}[result["decision"]]

if __name__ == "__main__":
    raise SystemExit(main())
