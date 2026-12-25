import csv,json,tempfile,threading,unittest,urllib.request,urllib.error
from pathlib import Path
from http.server import ThreadingHTTPServer
from zsg_tools.language_core import build
from zsg_tools.service import handler
from zsg_tools.source_pos import fit,predict
from zsg_tools.dictionary_release import prepare
class TestService(unittest.TestCase):
    def test_http(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"data.csv";db=Path(d)/"db.sqlite";p.write_text("id,english,zomi,part_of_speech\n1,fixture,token,noun\n")
            build(p,db);server=ThreadingHTTPServer(("127.0.0.1",0),handler(db));t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
            base=f"http://127.0.0.1:{server.server_port}"
            try:
                self.assertEqual(json.load(urllib.request.urlopen(base+"/v1/health"))["status"],"ok")
                req=urllib.request.Request(base+"/v1/lookup",data=b'{"query":"fixture","language":"en"}',headers={"Content-Type":"application/json"})
                self.assertEqual(json.load(urllib.request.urlopen(req))["matches"][0]["id"],"1")
                req=urllib.request.Request(base+"/v1/inspect",data=b'{"text":"one two"}',headers={"Content-Type":"application/json"})
                self.assertEqual(json.load(urllib.request.urlopen(req))["tokens"],2)
                with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(base+"/wrong")
                self.assertEqual(e.exception.code,404)
            finally:server.shutdown();server.server_close();t.join()
    def test_classifier(self):
        rows=[{"zomi":f"fixture{i}","part_of_speech":"noun" if i%2==0 else "verb"} for i in range(500)]
        m,r=fit(rows,100)
        self.assertEqual(sum(r["splits"].values()),500)
        self.assertIn(predict(m,"fixture22"),{"noun","verb"})
        self.assertTrue(0<=r["metrics"]["test"]["accuracy"]<=1)
    def test_unpinned_source(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"bad.csv";p.write_text("wrong")
            with self.assertRaises(ValueError):prepare(p,Path(d)/"output")
if __name__=="__main__":unittest.main()
