import csv
import json
import tempfile
import unittest
from pathlib import Path
from zsg_tools.validator import FIELDS, validate
from zsg_tools.__main__ import main

class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.file = self.root / "fixture.csv"

    def row(self, i=1):
        return dict(id=f"{i:03}", category="syntax", prompt=f"Synthetic fixture {i}",
                    answer="Not a linguistic example", review_status="approved",
                    reviewer="synthetic-test-only", review_date="2026-01-01",
                    source_ref="synthetic", source_group=f"synthetic-{i}",
                    rights_status="cleared", split="unassigned", authorship="human")

    def write(self, rows):
        with self.file.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
    def test_valid(self):
        self.write([self.row()])
        self.assertTrue(validate(self.file, 1)[1]["valid"])
    def test_duplicate_prompt(self):
        a,b = self.row(),self.row(2)
        b["prompt"] = a["prompt"].upper()
        self.write([a,b])
        self.assertFalse(validate(self.file, 2)[1]["valid"])
    def test_unreviewed(self):
        a=self.row(); a["review_status"]="draft"; self.write([a])
        self.assertFalse(validate(self.file, 1)[1]["valid"])
    def test_rights_missing(self):
        a=self.row(); a["rights_status"]="unknown"; self.write([a])
        self.assertFalse(validate(self.file, 1)[1]["valid"])
    def test_group_leakage(self):
        a,b=self.row(),self.row(2)
        a["split"]="train"; b["split"]="test"; b["source_group"]=a["source_group"]
        self.write([a,b])
        self.assertFalse(validate(self.file, 2)[1]["valid"])
    def test_export(self):
        a=self.row();self.write([a]); dest=self.root/"out.jsonl"
        self.assertEqual(main([str(self.file),"--expected","1","--export",str(dest)]),0)
        self.assertEqual(json.loads(dest.read_text()),a)
        self.assertNotEqual(main([str(self.file),"--expected","1","--export",str(dest)]),0)
    def test_bad_id(self):
        a=self.row();a["id"]="1";self.write([a])
        self.assertFalse(validate(self.file, 1)[1]["valid"])
    def test_wrong_count(self):
        self.write([self.row()])
        self.assertFalse(validate(self.file, 2)[1]["valid"])

if __name__ == "__main__":
    unittest.main()
