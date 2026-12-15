import json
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
        shutil.copytree(ROOT / "status", d / "status")
        return d

    def status(self, d, change):
        f = d / "status" / "status.json"
        doc = json.loads(f.read_text())
        change(doc)
        f.write_text(json.dumps(doc, indent=2) + "\n")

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

    # Must-fail fixtures for the program pin checks.
    def test_schema_pin_mismatch_fails(self):
        d = self.copy()
        f = d / "status" / "status.schema.json"
        f.write_text(f.read_text() + "\n")
        self.assertTrue(any("does not match its pin" in e for e in check_planning.check(d)))

    def test_short_source_commit_fails(self):
        d = self.copy()
        self.status(d, lambda doc: doc["source"].update(commit="9b38cf9"))
        self.assertTrue(any("full 40-character commit SHA" in e for e in check_planning.check(d)))

    def test_reported_task_missing_from_register_fails(self):
        d = self.copy()
        self.status(d, lambda doc: doc["tasks"].append(dict(doc["tasks"][0], task_id="KOS-STUDIO-009")))
        self.assertTrue(any("KOS-STUDIO-009" in e and "no row in TASKS.md" in e for e in check_planning.check(d)))

    def test_reported_execution_disagreeing_with_register_fails(self):
        d = self.copy()
        t = d / "planning" / "TASKS.md"
        t.write_text(t.read_text().replace("| V2-M1-STUDIO-001 | COMPLETE |", "| V2-M1-STUDIO-001 | IN_PROGRESS |", 1))
        self.assertTrue(any("disagrees" in e for e in check_planning.check(d)))

    # Must-fail fixtures for the credit check.
    def test_weight_column_in_register_fails(self):
        d = self.copy()
        t = d / "planning" / "TASKS.md"
        text = t.read_text().replace("| Dependency |", "| Dependency | Weight |", 1)
        t.write_text(text.replace("(done, D-166) |", "(done, D-166) | 4 |", 1))
        self.assertTrue(any("credit-bearing" in e for e in check_planning.check(d)))

    def test_credit_field_in_task_fails(self):
        d = self.copy()
        f = d / "planning" / "tasks" / "KOS-STUDIO-004" / "TASK.md"
        f.write_text(f.read_text() + "\nCredit: 4\n")
        self.assertTrue(any("credit-bearing" in e for e in check_planning.check(d)))


if __name__ == "__main__":
    unittest.main()
