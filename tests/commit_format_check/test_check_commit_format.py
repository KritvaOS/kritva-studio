import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "security"))
import check_commit_format as ccf  # noqa: E402

GOOD = "fix(planning): correct a record\n\nBody.\n\nTask: KOS-STUDIO-001\n"


class CommitFormat(unittest.TestCase):
    def test_good_message_passes(self):
        self.assertEqual(ccf.problems(GOOD), [])

    def test_docs_none_footer_passes(self):
        self.assertEqual(ccf.problems("docs(readme): fix a line\n\nTasks: None (record correction)\n"), [])

    # Must-fail fixtures.
    def test_missing_footer_fails(self):
        self.assertTrue(ccf.problems("fix(planning): correct a record\n"))

    def test_bad_header_fails(self):
        self.assertTrue(ccf.problems("Fixed things\n\nTask: KOS-STUDIO-001\n"))

    def test_none_footer_on_fix_fails(self):
        self.assertTrue(ccf.problems("fix(planning): x\n\nTasks: None (no task)\n"))

    def test_session_trailer_fails(self):
        self.assertTrue(ccf.problems(GOOD + "Claude-Session: abc\n"))


if __name__ == "__main__":
    unittest.main()
