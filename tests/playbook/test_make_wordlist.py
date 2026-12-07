import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[2] / "playbook" / "scripts" / "practice-only" / "make-wordlist.py"
SPEC = importlib.util.spec_from_file_location("make_wordlist", MODULE)
wordlist = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wordlist)


class WordlistTests(unittest.TestCase):
    def test_normalizes_deduplicates_and_adds_only_requested_suffixes(self):
        actual = wordlist.candidates(["blue", "Blue", "# comment", ""], ["7"])
        self.assertEqual(actual, sorted(set(actual)))
        self.assertIn("blue7", actual)
        self.assertIn("BLUE7", actual)
        self.assertNotIn("blue123", actual)

    def test_candidate_cap_stops_large_inputs(self):
        with self.assertRaises(ValueError):
            wordlist.candidates([f"word{i}" for i in range(5_001)], [str(i) for i in range(5)])


if __name__ == "__main__":
    unittest.main()
