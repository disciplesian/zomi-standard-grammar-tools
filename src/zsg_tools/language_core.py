"""ZRI language core: local Unicode inspection and source-preserving lexical search."""
import argparse
import csv
import hashlib
import json
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

def norm(s):return " ".join(unicodedata.normalize("NFC",s).casefold().split())
def tokenize(s):
    # Letters and marks, with internal apostrophe or hyphen retained.
    tokens=[];start=None
    for i,c in enumerate(s):
        word=unicodedata.category(c)[0] in {"L","M","N"}
        internal=c in "'’-" and start is not None and i+1<len(s) and unicodedata.category(s[i+1])[0] in {"L","M","N"}
        if word or internal:
            if start is None:start=i
        elif start is not None:
            tokens.append({"text":s[start:i],"start":start,"end":i});start=None
    if start is not None:tokens.append({"text":s[start:],"start":start,"end":len(s)})
    return tokens
def profile(s):
    ts=tokenize(s)
    return {"code_points":len(s),"tokens":len(ts),"unique_normalized_tokens":len({norm(x["text"]) for x in ts}),"nfc_changed":unicodedata.normalize("NFC",s)!=s,"tokens_with_offsets":ts}
def build(csv_path,db_path):
    p=Path(db_path)
    if p.exists():raise ValueError("database already exists")
    with Path(csv_path).open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f,strict=True)
        if not {"id","english","zomi","part_of_speech"}<=set(reader.fieldnames or []):raise ValueError("unexpected CSV schema")
        conn=sqlite3.connect(p)
        try:
            conn.execute("create table entries (id text primary key, english text not null, zomi text not null, part_of_speech text not null, en_key text not null, ctd_key text not null)")
            count=0
            for r in reader:
                if None in r or any(r.get(k) is None for k in ("id","english","zomi","part_of_speech")) or not r["id"].strip() or not norm(r["english"]) or not norm(r["zomi"]):raise ValueError("invalid lexical row")
                conn.execute("insert into entries values(?,?,?,?,?,?)",(r["id"],r["english"],r["zomi"],r["part_of_speech"],norm(r["english"]),norm(r["zomi"])));count+=1
            if not count:raise ValueError("empty dictionary")
            conn.execute("create index en_lookup on entries(en_key)");conn.execute("create index ctd_lookup on entries(ctd_key)");conn.commit()
        except BaseException:
            conn.close();p.unlink(missing_ok=True);raise
        conn.close()
        return {"records":count,"source_sha256":hashlib.sha256(Path(csv_path).read_bytes()).hexdigest()}
def lookup(db_path,query,language="ctd",limit=20):
    if language not in {"en","ctd"} or not isinstance(query,str) or not norm(query) or not 1<=limit<=100:raise ValueError("invalid query")
    column={"en":"en_key","ctd":"ctd_key"}[language];q=norm(query)
    uri=Path(db_path).resolve().as_uri()+"?mode=ro"
    with sqlite3.connect(uri,uri=True) as conn:
        conn.row_factory=sqlite3.Row
        rows=conn.execute("select id,english,zomi,part_of_speech from entries where "+column+"=? order by id limit ?",(q,limit)).fetchall()
    return {"matches":[dict(r) for r in rows],"mode":"exact","language":language,"limitations":"Dictionary source labels; no contextual analysis or translation."}
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="command",required=True)
    b=s.add_parser("build-index");b.add_argument("csv");b.add_argument("db");q=s.add_parser("lookup");q.add_argument("db");q.add_argument("query");q.add_argument("--language",choices=["ctd","en"],default="ctd");q.add_argument("--limit",type=int,default=20);t=s.add_parser("inspect");t.add_argument("text")
    a=p.parse_args(argv)
    try:r=build(a.csv,a.db) if a.command=="build-index" else lookup(a.db,a.query,a.language,a.limit) if a.command=="lookup" else profile(a.text)
    except (OSError,ValueError,sqlite3.Error,csv.Error):print(json.dumps({"error":"Invalid input or database."}));return 1
    print(json.dumps(r,ensure_ascii=False,indent=2));return 0
if __name__=="__main__":sys.exit(main())
