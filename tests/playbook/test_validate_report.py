import tempfile
import unittest
import importlib.util
from pathlib import Path

validator_path = Path(__file__).resolve().parents[2] / "playbook" / "scripts" / "validate-report.py"
spec = importlib.util.spec_from_file_location("validate_report", validator_path)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
validate = validator.validate


class ReportValidationTests(unittest.TestCase):
    def test_flags_prompts_and_missing_image(self):
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder) / "report.md"
            report.write_text(
                "# Assessment details\n# Executive summary\n# Scope and approach\n"
                "# Methodology\n# Host findings\n# Proof\n# Closeout and limitations\n"
                "[TARGET]\n![proof](missing.png)\n",
                encoding="utf-8",
            )
            errors = validate(report)
            self.assertTrue(any("template prompts" in error for error in errors))
            self.assertTrue(any("missing local image" in error for error in errors))

    def test_accepts_completed_structure_and_local_image(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "proof.png").write_bytes(b"image placeholder for path test")
            report = root / "report.md"
            report.write_text(
                "# Assessment details\n# Executive summary\n# Scope and approach\n"
                "# Methodology\n# Host findings\n# Proof\n# Closeout and limitations\n"
                "![proof](proof.png)\n",
                encoding="utf-8",
            )
            self.assertEqual(validate(report), [])


if __name__ == "__main__":
    unittest.main()
