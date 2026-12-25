"""Reference loopback-only ZRI language service. No network providers or user tracking."""
import argparse,json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from .language_core import lookup,profile
MAX_BYTES=64*1024
def handler(database):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send_json(self,status,data):
            blob=json.dumps(data,ensure_ascii=False).encode()
            self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Content-Length",str(len(blob)));self.end_headers();self.wfile.write(blob)
        def do_GET(self):
            if self.path=="/v1/health":self.send_json(200,{"status":"ok","scope":"local research reference","dictionary_configured":database.is_file()})
            else:self.send_json(404,{"error":"not found"})
        def do_POST(self):
            if self.path not in {"/v1/lookup","/v1/inspect"}:self.send_json(404,{"error":"not found"});return
            try:
                if self.headers.get("Content-Type","").split(";")[0]!="application/json":raise ValueError()
                size=int(self.headers.get("Content-Length","0"))
                if not 0<size<=MAX_BYTES:raise ValueError()
                r=json.loads(self.rfile.read(size))
                if not isinstance(r,dict):raise ValueError()
                if self.path=="/v1/lookup":
                    query=r.get("query");lang=r.get("language","ctd");limit=r.get("limit",20)
                    if not isinstance(query,str) or len(query)>300 or type(limit) is not int:raise ValueError()
                    result=lookup(database,query,lang,limit)
                else:
                    t=r.get("text")
                    if not isinstance(t,str) or len(t)>5000:raise ValueError()
                    result=profile(t)
            except (ValueError,TypeError,KeyError,UnicodeError):self.send_json(400,{"error":"invalid request"});return
            except Exception:self.send_json(503,{"error":"research data unavailable"});return
            self.send_json(200,result)
    return Handler
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db",type=Path,required=True);p.add_argument("--port",type=int,default=8765);a=p.parse_args()
    if not a.db.is_file():p.error("dictionary index missing")
    if not 1024<=a.port<=65535:p.error("invalid port")
    with ThreadingHTTPServer(("127.0.0.1",a.port),handler(a.db)) as server:server.serve_forever()
if __name__=="__main__":main()
