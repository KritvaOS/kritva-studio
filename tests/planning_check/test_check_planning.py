import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_planning  # noqa: E402


class PlanningCheck(unittest.TestCase):
    def copy(self):
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copytree(ROOT / "planning", d / "planning")
        return d

    def test_repository_records_pass(self):
        self.assertEqual(check_planning.check(ROOT), [])

    def test_duplicate_id_fails(self):
        d = self.copy()
        t = d / "planning" / "TASKS.md"
        row = next(l for l in t.read_text().splitlines() if l.startswith("| KOS-STUDIO-001"))
        t.write_text(t.read_text() + row + "\n")
        self.assertTrue(any("duplicate" in e for e in check_planning.check(d)))

    def test_bad_status_fails(self):
        d = self.copy()
        t = d / "planning" / "TASKS.md"
        t.write_text(t.read_text().replace("| PROPOSED |", "| ACCEPTED |", 1))
        self.assertTrue(any("status" in e for e in check_planning.check(d)))

    def test_missing_criteria_fails(self):
        d = self.copy()
        (d / "planning" / "tasks" / "KOS-STUDIO-002" / "ACCEPTANCE_CRITERIA.md").unlink()
        self.assertTrue(any("missing" in e for e in check_planning.check(d)))


if __name__ == "__main__":
    unittest.main()
