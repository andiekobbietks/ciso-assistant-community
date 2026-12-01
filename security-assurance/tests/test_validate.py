import hashlib, json, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate import safe_evidence_path, validate_bundle

class EvidenceBundleTests(unittest.TestCase):
    def make_bundle(self, root):
        raw = root / "raw.json"
        raw.write_text('{"synthetic": true}\n', encoding="utf-8")
        digest = hashlib.sha256(raw.read_bytes()).hexdigest()
        manifest = {
            "schema_version": "1.0.0", "run_id": "test-run",
            "scope": {"repository": "example/repo", "commit": "0123456789abcdef0123456789abcdef01234567"},
            "collected_at": "2026-12-01T10:00:00Z",
            "collector": {"name": "unit-test", "version": "1", "environment": "temporary"},
            "policy_version": "test-1",
            "evidence": [{"id": "ev-1", "path": "raw.json", "sha256": digest, "media_type": "application/json", "source": "unit-test", "collected_at": "2026-12-01T10:00:00Z"}]
        }
        manifest_path = root / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        findings = root / "findings"
        findings.mkdir()
        finding = {
            "schema_version": "1.0.0", "id": "F-1", "title": "Synthetic test",
            "status": "informational", "severity": "informational", "confidence": "high",
            "asset": {"type": "repository", "identifier": "example/repo"},
            "evidence_refs": ["ev-1"], "first_observed": "2026-12-01T10:00:00Z",
            "provenance": {"repository": "example/repo", "commit": "0123456789abcdef0123456789abcdef01234567", "collector": "unit-test", "collector_version": "1", "policy_version": "test-1", "collected_at": "2026-12-01T10:00:00Z"}
        }
        (findings / "finding.json").write_text(json.dumps(finding), encoding="utf-8")
        return manifest_path, findings

    def test_valid_bundle_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); manifest, findings = self.make_bundle(root)
            self.assertEqual(validate_bundle(root, manifest, findings), [])

    def test_modified_evidence_fails_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); manifest, findings = self.make_bundle(root)
            (root / "raw.json").write_text("tampered", encoding="utf-8")
            self.assertTrue(any("digest mismatch" in e for e in validate_bundle(root, manifest, findings)))

    def test_unknown_evidence_reference_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); manifest, findings = self.make_bundle(root)
            path = findings / "finding.json"
            finding = json.loads(path.read_text(encoding="utf-8"))
            finding["evidence_refs"] = ["missing-evidence"]
            path.write_text(json.dumps(finding), encoding="utf-8")
            self.assertTrue(any("unknown evidence reference" in e for e in validate_bundle(root, manifest, findings)))

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                safe_evidence_path(Path(tmp), "../outside.json")

    def test_windows_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                safe_evidence_path(Path(tmp), r"..\\outside.json")

    def test_symlink_component_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            outside = root / "outside"
            outside.mkdir()
            (outside / "evidence.json").write_text("{}", encoding="utf-8")
            (root / "linked").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                safe_evidence_path(root, "linked/evidence.json")

if __name__ == "__main__":
    unittest.main()
