"""ZRI pinned dictionary export: prepare minimal lexical fields using owner-authorized source."""
import argparse,csv,hashlib,json,re,unicodedata
from pathlib import Path
SOURCE_SHA256="c5feab441b6009426b68bf93c1af48fc2339b3e8d77ba9ada10cdd965fe258cf"
FIELDS=("id","english","part_of_speech","zomi","Meaning","also_means","Examples","search_count")
OUT=("id","english","zomi","part_of_speech")
PATTERN=re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|https?://|www\.|\b(?:\+?\d[\s().-]*){9,}\b",re.I)
def prepare(source,out,*,private_only=False):
    if private_only is not True:
        raise ValueError("dictionary distribution on hold; private research preparation requires explicit private_only=True")
    raw=Path(source).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCE_SHA256:raise ValueError("source bytes do not match owner authorization")
    import io
    reader=csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline=""),strict=True)
    if tuple(reader.fieldnames or [])!=FIELDS:raise ValueError("unexpected source columns")
    rows=[];counts={"source_records":0,"excluded_sensitive_pattern":0,"excluded_control":0,"excluded_long":0,"excluded_blank":0};ids=set()
    for i,r in enumerate(reader,1):
        counts["source_records"]+=1
        if None in r or any(v is None for v in r.values()) or not r["id"].strip() or r["id"] in ids:raise ValueError("invalid source row or ID")
        ids.add(r["id"]);v=[r[k] for k in ("english","zomi","part_of_speech")]
        if not v[0].strip() or not v[1].strip():counts["excluded_blank"]+=1;continue
        if any(any(unicodedata.category(c) in {"Cc","Cs","Cf"} for c in x) for x in v):counts["excluded_control"]+=1;continue
        if any(PATTERN.search(x) for x in v):counts["excluded_sensitive_pattern"]+=1;continue
        if any(len(x)>300 for x in v):counts["excluded_long"]+=1;continue
        rows.append(dict(id=f"zri-dict-{i:05d}",english=v[0],zomi=v[1],part_of_speech=v[2]))
    if counts["source_records"]!=25218:raise ValueError("unexpected source row count")
    path=Path(out);path.mkdir(parents=True,exist_ok=True)
    dest=path/"dictionary.csv"
    with dest.open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=OUT,lineterminator="\n");w.writeheader();w.writerows(rows)
    counts.update(distribution_class="restricted_dictionary",publication_approved=False,prepared_records=len(rows),blank_pos=sum(not r["part_of_speech"].strip() for r in rows),source_sha256=SOURCE_SHA256,release_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),release_bytes=dest.stat().st_size)
    with (path/"preparation-report.json").open("x",encoding="utf-8") as f:json.dump(counts,f,indent=2);f.write("\n")
    return counts
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("source");p.add_argument("out");p.add_argument("--private-only",action="store_true",help="prepare only in a restricted local workspace; not for publication");a=p.parse_args()
    try:print(json.dumps(prepare(a.source,a.out,private_only=a.private_only),indent=2))
    except (OSError,ValueError,csv.Error):p.exit(1,"Preparation blocked: check source and output.\n")
if __name__=="__main__":main()
