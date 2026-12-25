"""ZRI benchmark harness; offline, reviewed references, aggregate metrics only."""
import argparse
import collections
import hashlib
import json
import sys
import unicodedata
from pathlib import Path

TRACKS = {
    "ZomiBench": "exact_match",
    "ZomiMT-Bench": "chrf",
    "ZomiSpeech-Bench": "wer",
    "ZomiGrammar-Bench": "exact_match",
    "ZomiOCR-Bench": "cer",
    "ZomiCulture-Bench": "human_rubric",
}
def nfc(s):
    return unicodedata.normalize("NFC", s)
def normalized(s):
    return " ".join(nfc(s).casefold().split())
def key(s):
    return hashlib.sha256(normalized(s).encode()).hexdigest()
def edit(a,b):
    prev = list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur = [i]
        for j,y in enumerate(b,1):
            cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
        prev = cur
    return prev[-1]
def grams(s,n):
    return collections.Counter(s[i:i+n] for i in range(len(s)-n+1))
def chrf(ref,hyp):
    # Sentence-level chrF beta=2, character 1-6 grams, effective orders only.
    ref="".join(nfc(ref).split()); hyp="".join(nfc(hyp).split())
    if not ref or not hyp: return float(ref==hyp)
    pairs=[]
    for n in range(1,7):
        r,h=grams(ref,n),grams(hyp,n)
        if not r or not h: continue
        overlap=sum((r&h).values())
        pairs.append((overlap/sum(h.values()),overlap/sum(r.values())))
    if not pairs:return 0.0
    p=sum(x for x,y in pairs)/len(pairs);r=sum(y for x,y in pairs)/len(pairs)
    return 5*p*r/(4*p+r) if p+r else 0.0
def load(path):
    data=[]
    with Path(path).open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data
def index(rows, required):
    result={}
    for row in rows:
        if not isinstance(row,dict) or any(k not in row for k in required):
            raise ValueError("invalid record fields")
        ident=row["id"]
        if not isinstance(ident,str) or not ident.strip() or ident in result:
            raise ValueError("missing or duplicate id")
        result[ident]=row
    return result
def evaluate(cases, predictions, development, track):
    if track not in TRACKS: raise ValueError("unknown track")
    a=index(cases,("id","input","reference","source_group","review_status","rights_status","split"))
    b=index(predictions,("id",))
    if not a or a.keys()!=b.keys(): raise ValueError("empty or mismatched cases/predictions")
    dev_groups=set();dev_hashes=set();dev_speakers=set()
    for row in development:
        if not isinstance(row,dict) or row.get("split") not in {"train","validation"} or not isinstance(row.get("source_group"),str) or not row["source_group"].strip() or not isinstance(row.get("input_sha256"),str) or len(row["input_sha256"])!=64:
            raise ValueError("invalid development inventory")
        dev_groups.add(row["source_group"]);dev_hashes.add(row["input_sha256"])
        if isinstance(row.get("speaker_group"),str):dev_speakers.add(row["speaker_group"])
    metric=TRACKS[track];scores=[];errors=units=0;rubrics=collections.Counter()
    for ident,r in a.items():
        if r["review_status"]!="approved" or r["rights_status"]!="cleared" or r["split"]!="test":
            raise ValueError("unapproved, uncleared, or non-test reference")
        if any(not isinstance(r[x],str) or not r[x].strip() for x in ("input","reference","source_group")):
            raise ValueError("empty reference or source group")
        if max(len(r["input"]),len(r["reference"]))>20000:raise ValueError("reference exceeds limit")
        if r["source_group"] in dev_groups or key(r["input"]) in dev_hashes:
            raise ValueError("development/test overlap")
        if track=="ZomiSpeech-Bench":
            if not isinstance(r.get("speaker_group"),str) or not r["speaker_group"].strip() or r["speaker_group"] in dev_speakers:
                raise ValueError("missing or overlapping speaker group")
        p=b[ident]
        if metric=="human_rubric":
            if not isinstance(p.get("reviewer"),str) or not p["reviewer"].strip() or p.get("review_status")!="approved":
                raise ValueError("human rubric requires approved reviewer")
            for field in ("factual_accuracy","cultural_respect","source_grounding","linguistic_quality"):
                v=p.get(field)
                if type(v) is not int or not 0<=v<=4:raise ValueError("invalid rubric score")
                rubrics[field]+=v
            continue
        h=p.get("prediction")
        if not isinstance(h,str) or len(h)>20000:raise ValueError("invalid prediction")
        ref=nfc(r["reference"]);h=nfc(h)
        if metric=="exact_match":scores.append(float(normalized(ref)==normalized(h)))
        if metric=="chrf":scores.append(chrf(ref,h))
        if metric=="wer":seq1,seq2=ref.split(),h.split();errors+=edit(seq1,seq2);units+=len(seq1)
        if metric=="cer":errors+=edit(ref,h);units+=len(ref)
    result={"track":track,"metric":metric,"cases":len(a),"development_inventory_records":len(development),
            "limitations":"Declared rights and review only; exact overlap checks only. Scores are not a linguistic certification."}
    if metric=="human_rubric": result["mean_rubric_0_to_4"]={k:round(v/len(a),6) for k,v in sorted(rubrics.items())}
    elif metric in {"wer","cer"}:result.update(value=errors/units,errors=errors,reference_units=units)
    else:result["value"]=sum(scores)/len(scores)
    return result
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--track",choices=TRACKS,required=True);p.add_argument("--cases",required=True);p.add_argument("--predictions",required=True);p.add_argument("--development-inventory",required=True)
    args=p.parse_args(argv)
    try:result=evaluate(load(args.cases),load(args.predictions),load(args.development_inventory),args.track)
    except (ValueError,OSError,TypeError,KeyError):print(json.dumps({"passed":False,"error":"Invalid, uncleared, overlapping, or incomplete benchmark inputs."}));return 1
    print(json.dumps(result,indent=2));return 0
if __name__=="__main__":sys.exit(main())
