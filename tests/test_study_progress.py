from __future__ import annotations

import importlib.util
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "study" / "scripts" / "progress.py"
spec = importlib.util.spec_from_file_location("study_progress", MODULE_PATH)
progress = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(progress)


class StudyProgressTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.plan = self.base / "calendar.md"
        self.plan.write_text((ROOT / "study" / "04-90-day-calendar.md").read_text(encoding="utf-8"), encoding="utf-8")
        self.private = self.base / "private"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_calendar_has_exactly_90_ordered_days(self) -> None:
        days = progress.parse_days(self.plan)
        self.assertEqual([day["number"] for day in days], list(range(1, 91)))

    def test_start_creates_private_answer_checklist_and_refuses_overwrite(self) -> None:
        now = datetime.fromisoformat("2026-12-07T09:00:00+11:00")
        note = progress.start_day(self.plan, self.private, 3, now)
        text = note.read_text(encoding="utf-8")
        self.assertIn("Q1:", text)
        self.assertIn("  - [ ] A", text)
        self.assertIn("- Q5:\n  - [ ] A", text)
        self.assertIn("[ ] solid", text)
        with self.assertRaises(FileExistsError):
            progress.start_day(self.plan, self.private, 3, now)

    def test_complete_records_score_status_and_checks_calendar(self) -> None:
        start = datetime.fromisoformat("2026-12-07T09:00:00+11:00")
        end = datetime.fromisoformat("2026-12-07T10:30:00+11:00")
        progress.start_day(self.plan, self.private, 1, start)
        progress.complete_day(self.plan, self.private, 1, end, quiz_score=4, status="struggled")
        self.assertIn("- [x] **Day 01", self.plan.read_text(encoding="utf-8"))
        history = progress.load_history(self.private)
        self.assertEqual(history["1"]["quiz_score"], 4)
        self.assertEqual(history["1"]["status"], "struggled")
        self.assertEqual(history["1"]["minutes"], 90)

    def test_report_flags_weak_day_without_reading_private_note_contents(self) -> None:
        note = progress.start_day(self.plan, self.private, 8)
        note.write_text("PRIVATE_MARKER_DO_NOT_REPORT", encoding="utf-8")
        progress.complete_day(self.plan, self.private, 8, quiz_score=2, status="needs-work")
        report = progress.build_report(self.plan, self.private)
        self.assertIn("[Day 08](../../study/04-90-day-calendar.md#day-08) (needs-work", report)
        self.assertIn("2/5", report)
        self.assertNotIn("PRIVATE_MARKER_DO_NOT_REPORT", report)

    def test_rejects_invalid_quiz_score_and_status(self) -> None:
        with self.assertRaises(ValueError):
            progress.complete_day(self.plan, self.private, 1, quiz_score=6)
        with self.assertRaises(ValueError):
            progress.complete_day(self.plan, self.private, 1, status="great")


if __name__ == "__main__":
    unittest.main()
