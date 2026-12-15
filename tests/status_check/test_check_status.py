import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_status  # noqa: E402


class StatusCheck(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads((ROOT / "status" / "status.schema.json").read_text())
        self.doc = json.loads((ROOT / "status" / "status.json").read_text())

    def errors(self, doc=None, schema=None):
        return check_status.validate(self.doc if doc is None else doc, self.schema if schema is None else schema)

    def test_repository_report_is_valid(self):
        self.assertEqual(self.errors(), [])

    def test_cli_passes_on_repository_and_fails_on_bad_report(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_status.main([str(ROOT / "status")]), 0)
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copytree(ROOT / "status", d / "status")
        bad = dict(self.doc, schema_version="1.0")
        (d / "status" / "status.json").write_text(json.dumps(bad))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_status.main([str(d / "status")]), 1)

    # Must-fail fixtures: each is a report the schema rejects.
    def test_unknown_readiness_fails(self):
        doc = json.loads(json.dumps(self.doc))
        doc["tasks"][0]["readiness"] = "READY"
        self.assertTrue(any("readiness" in e for e in self.errors(doc)))

    def test_extra_task_field_fails(self):
        doc = json.loads(json.dumps(self.doc))
        doc["tasks"][0]["acceptance"] = "PASS"
        self.assertTrue(any("acceptance" in e for e in self.errors(doc)))

    def test_missing_required_field_fails(self):
        doc = json.loads(json.dumps(self.doc))
        del doc["updated_at"]
        self.assertTrue(any("updated_at" in e for e in self.errors(doc)))

    def test_short_commit_fails(self):
        doc = json.loads(json.dumps(self.doc))
        doc["source"]["commit"] = "9b38cf9"
        self.assertTrue(any("source.commit" in e for e in self.errors(doc)))

    def test_bad_timestamp_fails(self):
        doc = json.loads(json.dumps(self.doc))
        doc["updated_at"] = "2026-12-09 16:45"
        self.assertTrue(any("updated_at" in e for e in self.errors(doc)))

    def test_wrong_type_fails(self):
        doc = json.loads(json.dumps(self.doc))
        doc["tasks"] = {}
        self.assertTrue(any("tasks" in e for e in self.errors(doc)))

    def test_unsupported_schema_keyword_is_an_error_not_a_pass(self):
        schema = json.loads(json.dumps(self.schema))
        schema["properties"]["repo"]["maxLength"] = 3
        self.assertTrue(any("unsupported schema keyword" in e for e in self.errors(schema=schema)))


if __name__ == "__main__":
    unittest.main()
