import importlib.util
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

MODULE = Path(__file__).resolve().parents[2] / "playbook" / "scripts" / "exam_clock.py"
SPEC = importlib.util.spec_from_file_location("exam_clock", MODULE)
clock = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(clock)


class ExamClockTests(unittest.TestCase):
    def test_timeline_uses_duration_and_offsets(self):
        start = datetime(2026, 12, 7, 9, tzinfo=timezone(timedelta(hours=11)))
        end, rows = clock.timeline(start, 1425, [{"minute": 30, "label": "ready"}])
        self.assertEqual(end, start + timedelta(minutes=1425))
        self.assertEqual(rows[0][0], start + timedelta(minutes=30))

    def test_example_config_is_valid_and_has_final_checkpoint(self):
        duration, points = clock.read_config(clock.ROOT / "config.example.json")
        self.assertEqual(points[-1]["minute"], duration)


if __name__ == "__main__":
    unittest.main()
