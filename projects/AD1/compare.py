"""Match the independent Taylor bounds and distinguish wrong signs from ties."""
import csv
from collections import Counter
from fractions import Fraction as F
with open('scores.csv') as f:rows={r['id']:r for r in csv.DictReader(f)}
todo={(i,str(k),str(L)) for i in rows for k in (64,32,16) for L in (1,2)}
with open('independent.csv') as f:
    for q in csv.DictReader(f):
        k=q['k']
        r=rows[q['id']]
        todo.remove((q['id'],k,q['L']))
        w='call' if q['L']=='1' else 'wide'
        assert q['moment']==r['exact_'+w] and q['fourier']==r[w+k]
assert not todo
print('independent exact and frequency decisions match on',6*len(rows),'rows')
def sign(x):return int(x>0)-int(x<0)
for tag in ('breadth_sign','log64','log32','log16'):
    counts=Counter()
    for i,r in rows.items():
        if not i.isdigit():continue
        truth=sign(F(r['truth']))
        estim=float(r[tag])
        vote=sign(estim) if abs(estim)>1e-9 else 0
        counts['tie' if not truth else 'unequal',vote*truth if truth else abs(vote)]+=1
    print(tag,sorted(counts.items()))
assert all(rows['two0'][w]==rows['two1'][w] for w in ('w2','w3','w4'))
