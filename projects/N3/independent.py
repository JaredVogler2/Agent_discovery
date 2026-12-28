"""Audit the blind scoring round in integer tenths without using the detector."""
import csv,hashlib
from collections import defaultdict,Counter
from decimal import Decimal
from pathlib import Path
assert hashlib.sha256(Path('seed.txt').read_text().strip().encode()).hexdigest() in Path('seed-commitment.md').read_text()
def read(file):
    return list(csv.DictReader(open(file+'.csv')))
seen=defaultdict(list)
score=Counter()
for x,k,p in zip(read('challenge'),read('key'),read('predictions'),strict=True):
    assert x['id']==k['id']==p['id']
    ch=int(k['channel'])
    t=[[Decimal(x[f't{i}_{j}'])*10 for j in (1,2,3)] for i in range(6)]
    assert all(v==int(v) for row in t for v in row)
    seen[k['pair'],k['kind']].append((ch,list(map(sum,t))))
    for field,cut in [('change',3),('post',2)]:
        z=[sum(col[3:])-(sum(col[:3]) if field=='change' else 0) for col in zip(*t)]
        chosen=[j+1 for j,v in enumerate(z) if all(u-v>cut for i,u in enumerate(z) if i!=j)]
        prediction=next(iter(chosen),0)
        assert prediction==int(p[field])
        score[k['kind'],field,bool(ch),ch==prediction]+=1
assert len(seen)==196
for pair in seen.values():
    (c,a),(d,b)=sorted(pair)
    assert c==0<d<=3 and a==b
for row,count in sorted(score.items()):print(*row,count)
