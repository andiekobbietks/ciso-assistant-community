import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from policy_evaluate import evaluate

class PolicyEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.policy = {
            "policy_id": "test-policy",
            "block_at_or_above": ["critical", "high"],
            "unknown_severity": "inconclusive",
            "excluded_statuses": ["false_positive", "fixed", "not_affected", "informational"]
        }

    def test_high_fails(self):
        result = evaluate([{"id": "F-1", "status": "open", "severity": "high"}], self.policy)
        self.assertEqual(result["decision"], "FAIL")

    def test_low_passes(self):
        result = evaluate([{"id": "F-2", "status": "open", "severity": "low"}], self.policy)
        self.assertEqual(result["decision"], "PASS")

    def test_unknown_is_inconclusive(self):
        result = evaluate([{"id": "F-3", "status": "open", "severity": "unknown"}], self.policy)
        self.assertEqual(result["decision"], "INCONCLUSIVE")

    def test_accepted_risk_without_exception_is_inconclusive(self):
        result = evaluate([{"id": "F-4", "status": "accepted_risk", "severity": "critical"}], self.policy)
        self.assertEqual(result["decision"], "INCONCLUSIVE")

    def test_accepted_risk_with_exception_reference_passes(self):
        result = evaluate([{"id": "F-4", "status": "accepted_risk", "severity": "critical", "exception_ref": "EX-1"}], self.policy)
        self.assertEqual(result["decision"], "PASS")

    def test_failure_takes_precedence(self):
        result = evaluate([
            {"id": "F-5", "status": "open", "severity": "unknown"},
            {"id": "F-6", "status": "open", "severity": "critical"}
        ], self.policy)
        self.assertEqual(result["decision"], "FAIL")

    def test_empty_findings_is_inconclusive(self):
        result = evaluate([], self.policy)
        self.assertEqual(result["decision"], "INCONCLUSIVE")

if __name__ == "__main__":
    unittest.main()
