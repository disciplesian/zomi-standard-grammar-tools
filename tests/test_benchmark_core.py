import csv
import tempfile
import unittest
from pathlib import Path
from zsg_tools.benchmark import evaluate,key,chrf
from zsg_tools.language_core import tokenize,build,lookup,profile
class BenchmarkCore(unittest.TestCase):
    def setUp(self):
        self.r=dict(id="a",input="synthetic input",reference="one two",source_group="heldout",review_status="approved",rights_status="cleared",split="test",speaker_group="test-speaker")
        self.p=dict(id="a",prediction="one")
    def test_exact(self):
        self.assertEqual(evaluate([self.r],[dict(self.p,prediction="ONE TWO")],[],"ZomiGrammar-Bench")["value"],1)
    def test_wer(self):
        self.assertEqual(evaluate([self.r],[self.p],[],"ZomiSpeech-Bench")["value"],0.5)
    def test_cer(self):
        self.assertEqual(evaluate([self.r],[self.p],[],"ZomiOCR-Bench")["errors"],4)
    def test_chrf(self):
        self.assertEqual(chrf("example","example"),1)
        self.assertEqual(chrf("abc","xyz"),0)
    def test_overlap(self):
        with self.assertRaises(ValueError):evaluate([self.r],[self.p],[dict(split="train",source_group="other",input_sha256=key(self.r["input"]))],"ZomiBench")
    def test_speaker_overlap(self):
        with self.assertRaises(ValueError):evaluate([self.r],[self.p],[dict(split="train",source_group="other",input_sha256=key("different"),speaker_group="test-speaker")],"ZomiSpeech-Bench")
    def test_unapproved(self):
        with self.assertRaises(ValueError):evaluate([dict(self.r,review_status="draft")],[self.p],[],"ZomiBench")
    def test_rubric(self):
        p=dict(id="a",reviewer="fixture",review_status="approved",factual_accuracy=4,cultural_respect=3,source_grounding=2,linguistic_quality=1)
        self.assertEqual(evaluate([self.r],[p],[],"ZomiCulture-Bench")["mean_rubric_0_to_4"]["cultural_respect"],3)
    def test_offsets(self):
        s="é e\u0301 can't test-word";self.assertTrue(profile(s)["nfc_changed"])
        self.assertEqual([s[t["start"]:t["end"]] for t in tokenize(s)],["é","e\u0301","can't","test-word"])
    def test_index(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.csv";db=Path(d)/"a.sqlite"
            with p.open("w",newline="") as f:
                w=csv.writer(f);w.writerow(["id","english","zomi","part_of_speech"]);w.writerows([["1","fixture","test","n"],["2","fixture","different","v"]])
            self.assertEqual(build(p,db)["records"],2)
            self.assertEqual(len(lookup(db,"FIXTURE","en")["matches"]),2)
            self.assertEqual(lookup(db,"test","ctd")["matches"][0]["id"],"1")
            self.assertEqual(lookup(db,"' OR 1=1","en")["matches"],[])
            with self.assertRaises(ValueError):build(p,db)
if __name__=="__main__":unittest.main()
