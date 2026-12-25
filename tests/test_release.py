import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from zsg_tools.release import audit_dataset, audit_manifest, safe_relative

class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.sample = dict(id="1",source_group="g1",source_ref="synthetic",license="CC-BY-4.0",review_status="approved",rights_status="cleared",split="train",source_text="Synthetic input",target_text="Synthetic output")
    def rows(self,*rows):
        f=self.root/"data.jsonl"; f.write_text("".join(json.dumps(r)+"\n" for r in rows),encoding="utf-8"); return f
    def test_pass(self):
        self.assertTrue(audit_dataset(self.rows(self.sample),"parallel")["passed"])
    def test_overlap(self):
        r=dict(self.sample,id="2",split="test",source_text=" SYNTHETIC  INPUT ",target_text="Different")
        e=audit_dataset(self.rows(self.sample,r),"parallel")["errors"]
        self.assertEqual(e["source_group_overlap"],1); self.assertEqual(e["normalized_input_overlap"],1)
    def test_unapproved(self):
        r=dict(self.sample,review_status="draft",rights_status="unknown",license="CC-BY-NC-4.0")
        e=audit_dataset(self.rows(r),"parallel",True)["errors"]
        self.assertEqual(set(e),{"review_not_approved","rights_not_cleared","provider_license_requires_review"})
    def test_lexicon_polysemy(self):
        a=dict(self.sample,headword="fixture",definition="one")
        b=dict(a,id="2",definition="two")
        self.assertTrue(audit_dataset(self.rows(a,b),"lexicon")["passed"])
    def test_speaker_overlap(self):
        a=dict(self.sample,transcript="fixture",speaker_group="s",audio_path="audio/a.wav")
        b=dict(a,id="2",source_group="g2",split="test",transcript="different")
        self.assertIn("speaker_overlap",audit_dataset(self.rows(a,b),"speech")["errors"])
    def test_duplicate_json_keys(self):
        f=self.root/"bad.jsonl";f.write_text('{"id":1,"id":2}\n')
        self.assertIn("invalid_json_or_utf8",audit_dataset(f,"text")["errors"])
    def test_normalization_counts(self):
        r=dict(self.sample,source_text="e\u0301")
        self.assertEqual(audit_dataset(self.rows(r),"parallel")["non_nfc_records"],1)
    def manifest(self,rel="asset.txt",**updates):
        blob=b"synthetic"; (self.root/"asset.txt").write_bytes(blob)
        d=dict(template_only=False,publisher="Zomi Research Institute",display_language="Zomi",language_code="ctd",artifact_type="dataset",version="0.1",license="CC-BY-4.0",publication_approved=True,distribution_class="public_reviewed_nonrestricted",files=[dict(path=rel,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob))])
        d.update(updates); f=self.root/"manifest.json";f.write_text(json.dumps(d));return f
    def test_hash_and_tamper(self):
        f=self.manifest(); self.assertTrue(audit_manifest(f,self.root)["passed"])
        (self.root/"asset.txt").write_text("changed")
        self.assertIn("checksum_mismatch",audit_manifest(f,self.root)["errors"])
    def test_traversal_and_template(self):
        f=self.manifest("../asset.txt",template_only=True,publication_approved=False)
        self.assertEqual(set(audit_manifest(f,self.root)["errors"]),{"unsafe_file_path","template_not_release","publication_not_approved"})
    def test_dictionary_hold(self):
        for marker in ("restricted_dictionary", "zomi-dictionary-research-dataset", "633247dcee4a0b086ccdfcd91d14c8a36798fb24fbdb2db23616e05dcafb178e"):
            f=self.manifest(source_ref=marker)
            self.assertIn("restricted_dictionary_distribution_hold",audit_manifest(f,self.root)["errors"])
    def test_missing_distribution_class(self):
        f=self.manifest(distribution_class=None)
        self.assertIn("distribution_class_not_public_reviewed",audit_manifest(f,self.root)["errors"])
    def test_dictionary_preparation_defaults_closed(self):
        from zsg_tools.dictionary_release import prepare
        with self.assertRaisesRegex(ValueError,"distribution on hold"):
            prepare(self.root/"missing.csv",self.root/"new-output")
        self.assertFalse((self.root/"new-output").exists())
    def test_release_credential_screen(self):
        from zsg_tools.secret_screen import contains_sensitive_material
        token = ('gh'+'p_'+'A'*36).encode()
        f=self.manifest(); path=self.root/'asset.txt'; path.write_bytes(b'prefix '+token)
        self.assertTrue(contains_sensitive_material(path))
        doc=json.loads(f.read_text());doc['files'][0].update(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size);f.write_text(json.dumps(doc))
        result=audit_manifest(f,self.root)
        self.assertIn('possible_secret_material',result['errors'])
        self.assertNotIn(token.decode(),json.dumps(result))
    def test_key_filename_and_example(self):
        from zsg_tools.secret_screen import contains_sensitive_material
        f=self.root/'.env';f.write_text('PLACEHOLDER');self.assertTrue(contains_sensitive_material(f))
        g=self.root/'.env.example';g.write_text('PLACEHOLDER');self.assertFalse(contains_sensitive_material(g))
    def test_block_private_key_marker(self):
        from zsg_tools.secret_screen import sensitive_bytes
        self.assertTrue(sensitive_bytes(b'-----BEGIN '+b'PRIVATE KEY-----'))
    def test_symlink(self):
        f=self.manifest("link.txt")
        (self.root/"link.txt").symlink_to(self.root/"asset.txt")
        self.assertIn("unreadable_or_unsafe_file",audit_manifest(f,self.root)["errors"])
    def test_path_rules(self):
        for x in ("../a","/a","a/../b","a//b","C:/a","a\\b","./a"):
            self.assertFalse(safe_relative(x))
        self.assertTrue(safe_relative("audio/a.wav"))

if __name__ == "__main__":
    unittest.main()

