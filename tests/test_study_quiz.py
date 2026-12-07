from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CALENDAR = (ROOT / "study" / "04-90-day-calendar.md").read_text(encoding="utf-8")
QUIZ = (ROOT / "study" / "05-daily-quiz.md").read_text(encoding="utf-8")
ANSWERS = (ROOT / "study" / "06-quiz-answers.md").read_text(encoding="utf-8")


class DailyQuizTests(unittest.TestCase):
    def test_every_day_has_calendar_fields_and_one_checkbox(self) -> None:
        self.assertEqual(len(re.findall(r"^### Day \d{2}$", CALENDAR, re.M)), 90)
        self.assertEqual(len(re.findall(r"^- \[ \] \*\*Day \d{2} —", CALENDAR, re.M)), 90)
        for day in range(1, 91):
            section = re.search(rf"^### Day {day:02d}\n\n\*\*.+?\*\*\n(.*?)(?=^### Day |^## Days 85-90|^## Progress commands|\Z)", CALENDAR, re.M | re.S)
            self.assertIsNotNone(section, f"calendar day {day:02d}")
            for field in ("Read", "Objective", "Key skills", "Command drill", "IppSec", "Quiz"):
                self.assertIsNotNone(re.search(rf"^- \*\*{field}:\*\*", section.group(1), re.M), f"Day {day:02d} missing {field}")
            self.assertIn(f"05-daily-quiz.md#day-{day:02d}", section.group(1))

    def test_each_day_has_five_questions_and_five_explained_answers(self) -> None:
        for day in range(1, 91):
            quiz = re.search(rf"^### Day {day:02d}\n(.*?)(?=^### Day |^## Days |\Z)", QUIZ, re.M | re.S)
            answers = re.search(rf"^## Day {day:02d}\n(.*?)(?=^## Day |\Z)", ANSWERS, re.M | re.S)
            self.assertIsNotNone(quiz, f"quiz day {day:02d}")
            self.assertIsNotNone(answers, f"answer day {day:02d}")
            self.assertEqual(re.findall(r"^\*\*Question ([1-5])", quiz.group(1), re.M), ["1", "2", "3", "4", "5"])
            self.assertEqual(len(re.findall(r"^### Question [1-5]", answers.group(1), re.M)), 5)
            self.assertEqual(len(re.findall(r"\*\*Correct answer: [A-D]\.\*\*", answers.group(1))), 5)
            self.assertEqual(len(re.findall(r"\*\*Practice example:\*\*", answers.group(1))), 5)
            self.assertIn(f"04-90-day-calendar.md#day-{day:02d}", answers.group(1))


if __name__ == "__main__":
    unittest.main()
