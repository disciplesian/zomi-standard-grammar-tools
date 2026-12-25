import argparse, csv, hashlib, io, json, re, sys, unicodedata
from pathlib import Path
from collections import Counter
from datetime import date
SCHEMA = json.loads(Path(__file__).with_name('record.schema.json').read_text(encoding='utf-8'))
FIELDS = SCHEMA['required']
def norm(s): return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def validate(path, expected=300):
    errors=[]; rows=[]; ids=set(); prompts=set(); groups={}; counts=Counter()
    if type(expected) is not int or not 1<=expected<=1000000: raise ValueError('Invalid expected count')
    with Path(path).open('rb') as source: raw=source.read(50_000_001)
    if len(raw)>50_000_000: raise ValueError('CSV too large')
    with io.StringIO(raw.decode('utf-8-sig'),newline='') as f:
        reader=csv.DictReader(f,strict=True)
        if not reader.fieldnames or len(reader.fieldnames)!=len(FIELDS) or set(reader.fieldnames)!=set(FIELDS):
            return [], {'valid':False,'errors':['Unexpected or duplicate CSV headers'],'sha256':hashlib.sha256(raw).hexdigest()}
        for n,r in enumerate(reader,2):
            rows.append(r)
            def err(msg): errors.append(f'Row {n}: {msg}')
            if None in r or any(not isinstance(r.get(k),str) or not r[k].strip() for k in FIELDS):
                err('Missing, blank or excess fields'); continue
            i=r['id']; q=norm(r['prompt'])
            if not re.fullmatch(r'[0-9]{3,}',i): err('Invalid ID')
            if i in ids: err('Duplicate ID')
            ids.add(i)
            if q in prompts: err('Duplicate normalized prompt')
            prompts.add(q)
            for k,prop in SCHEMA['properties'].items():
                if 'enum' in prop and r[k] not in prop['enum']: err('Invalid '+k)
            for k in FIELDS:
                if any(unicodedata.category(c) in {'Cc','Cs'} and c not in '\n\r\t' for c in r[k]) or '\ufffd' in r[k]: err('Invalid control/replacement character in '+k)
            try:
                if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',r['review_date']): raise ValueError()
                date.fromisoformat(r['review_date'])
            except ValueError: err('Invalid review date')
            if r['review_status']!='approved': err('Not approved')
            if r['rights_status']!='cleared': err('Rights not cleared')
            g=norm(r['source_group']); s=r['split']
            if g in groups and groups[g]!=s: err('Source-group split leakage')
            groups[g]=s; counts[r['category']]+=1
    if len(rows)!=expected: errors.append(f'Expected {expected} rows; got {len(rows)}')
    if ids!={f'{i:03d}' for i in range(1,expected+1)}: errors.append('ID set does not match expected sequence')
    return rows, {'valid':not errors,'records':len(rows),'category_counts':dict(counts),'sha256':hashlib.sha256(raw).hexdigest(),'errors':errors,'limitations':'Structural checks only; no linguistic or rights verification; no near-duplicate analysis.'}
def main():
    p=argparse.ArgumentParser(); p.add_argument('csv'); p.add_argument('--expected',type=int,default=300); p.add_argument('--report',type=Path); a=p.parse_args()
    if a.expected<1: p.error('expected must be positive')
    try: _,report=validate(a.csv,a.expected)
    except (OSError,UnicodeError,csv.Error,ValueError) as e: report={'valid':False,'errors':[str(e)]}
    output=json.dumps(report,ensure_ascii=False,indent=2)
    if a.report:
        with a.report.open('x',encoding='utf-8') as f: f.write(output+'\n')
    print(output); return 0 if report['valid'] else 1
if __name__=='__main__': sys.exit(main())
