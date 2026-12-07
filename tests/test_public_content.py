import unittest

from tests.public_content.check_public import problem


class PublicGuardTest(unittest.TestCase):
    def test_blocks_private_paths_and_tokens(self):
        self.assertIsNotNone(problem("work/targets/box/notes.md", b"clean"))
        self.assertIsNotNone(problem("notes.md", b"ghp_" + b"A" * 25))
        self.assertIsNotNone(problem("notes.md", b"-----BEGIN " + b"PRIVATE KEY-----"))

    def test_allows_public_text(self):
        self.assertIsNone(problem("study/lessons/01-workflow.md", b"A synthetic lesson."))
        self.assertIsNone(problem("docs/summaries/README.md", b"Study summary index."))
        self.assertIsNone(problem("docs/summaries/000 - summary.md", b"Condensed original study notes."))
        self.assertIsNotNone(problem("docs/raw-transcript/000 - raw.md", b"local-only transcript"))

    def test_allows_documentation_addresses_and_blocks_real_ranges(self):
        self.assertIsNone(problem("example.md", b"Target 192.0.2.10; local 127.0.0.1"))
        private = b".".join((b"10", b"0", b"0", b"5"))
        public = b".".join((b"8", b"8", b"8", b"8"))
        self.assertIsNotNone(problem("example.md", b"Target " + private))
        self.assertIsNotNone(problem("example.md", b"Target " + public))


if __name__ == "__main__":
    unittest.main()
