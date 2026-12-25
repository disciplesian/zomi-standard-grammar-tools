"""Exploratory classifier of source dictionary POS labels, not contextual Zomi POS."""
import argparse,collections,csv,hashlib,json,math
from pathlib import Path
from .language_core import norm
def features(text):
    s="^"+norm(text)+"$"
    return collections.Counter(s[i:i+n] for n in (2,3,4) for i in range(len(s)-n+1))
def group_split(s):
    n=int(hashlib.sha256(s.encode()).hexdigest()[:8],16)%100
    return "train" if n<80 else "validation" if n<90 else "test"
def fit(rows,limit=4000):
    groups=collections.defaultdict(set)
    for r in rows:
        text=norm(r["zomi"]); label=r["part_of_speech"].strip()
        if text and label:groups[text].add(label)
    excluded=sum(len(v)!=1 for v in groups.values())
    parts={k:[] for k in ("train","validation","test")}
    for text,labels in sorted(groups.items()):
        if len(labels)==1:parts[group_split(text)].append((text,next(iter(labels))))
    prior=collections.Counter(y for _,y in parts["train"]);freq=collections.Counter()
    for x,_ in parts["train"]:freq.update(features(x))
    vocab=set(k for k,_ in sorted(freq.items(),key=lambda x:(-x[1],x[0]))[:limit])
    counts={k:collections.Counter() for k in prior}
    for x,y in parts["train"]:counts[y].update({k:v for k,v in features(x).items() if k in vocab})
    model={"format":"zri-source-pos-nb-v1","purpose":"predict dictionary source labels only","classes":dict(prior),"vocabulary":sorted(vocab),"counts":{k:dict(v) for k,v in counts.items()},"totals":{k:sum(v.values()) for k,v in counts.items()}}
    majority=prior.most_common(1)[0][0]
    result={"excluded_conflicting_normalized_forms":excluded,"unique_labeled_groups":len(groups),"splits":{k:len(v) for k,v in parts.items()},"features":len(vocab),"majority_class":majority,"metrics":{}}
    for split in ("validation","test"):
        actual=parts[split]; pairs=[(y,predict(model,x)) for x,y in actual];labels=sorted({y for y,_ in pairs}|{p for _,p in pairs})
        f1=[]
        for label in labels:
            tp=sum(a==p==label for a,p in pairs); fp=sum(p==label and a!=label for a,p in pairs);fn=sum(a==label and p!=label for a,p in pairs)
            f1.append(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
        result["metrics"][split]={"accuracy":sum(a==p for a,p in pairs)/len(pairs),"macro_f1":sum(f1)/len(f1),"majority_accuracy":sum(y==majority for _,y in actual)/len(actual),"groups":len(actual)}
    return model,result
def predict(model,x):
    f=features(x);v=set(model["vocabulary"]);n=len(v);total=sum(model["classes"].values())
    scores={}
    for label,c in model["classes"].items():
        score=math.log(c/total);den=model["totals"][label]+n
        for k,freq in f.items():
            if k in v:score+=freq*math.log((model["counts"][label].get(k,0)+1)/den)
        scores[label]=score
    return max(sorted(scores),key=scores.get)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv");p.add_argument("directory");a=p.parse_args()
    source=Path(a.csv);root=Path(a.directory);root.mkdir(parents=True,exist_ok=True)
    with source.open(encoding="utf-8-sig",newline="") as f:model,r=fit(list(csv.DictReader(f)))
    r["source_sha256"]=hashlib.sha256(source.read_bytes()).hexdigest();r["split_rule"]="SHA-256 of NFC casefolded whitespace-normalized Zomi field, 80/10/10 buckets. Single dictionary source; no independent corpus."
    r["limitations"]="Source-provided lexical POS labels, not independently reviewed Zomi contexts. Excludes ambiguous normalized forms. No contextual inference or accuracy certification."
    for name,value in (("model.json",model),("evaluation.json",r)):
        with (root/name).open("x",encoding="utf-8") as f:json.dump(value,f,ensure_ascii=False,separators=(",",":"));f.write("\n")
    print(json.dumps(r,indent=2))
if __name__=="__main__":main()
