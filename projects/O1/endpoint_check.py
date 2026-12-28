"""Independent direct integration of all recovered boundary trajectories."""
import csv,gzip,json
from collections import defaultdict,Counter
from fractions import Fraction as Q
from itertools import combinations
xs=defaultdict(list)
opened=set()
for block in ['development','reserved']:
    for r in csv.DictReader(open(block+'_panel.csv')):
        xs[block,r['sid']].append((Q(r['tokyo']),Q(r['jtwc'])))
    for r in csv.DictReader(open(block+'_results.csv')):
        if r['threshold']=='open':opened.add((block,r['sid'],r['case']))
totals=Counter()
def triple(box,i,j,k):
    a,b,c=box[i],box[j],box[k]
    lo=(c[0]-b[1])/(k-j)-(b[1]-a[0])/(j-i)
    hi=(c[1]-b[0])/(k-j)-(b[0]-a[1])/(j-i)
    return 2*max(lo,-hi)/(k-i)
with gzip.open('endpoints.jsonl.gz','rt') as f:
    for line in f:
        z=json.loads(line)
        block,sid,case=z['block'],z['sid'],z['case']
        opened.remove((block,sid,case))
        h=Q({'main':5,'wide20':20,'wide40':40,'tokyo':5,'jtwc':5}[case],100)
        box=[]
        for a,b in xs[block,sid]:
            if case=='tokyo':b=a
            if case=='jtwc':a=b
            box.append((min(a,b)-h,max(a,b)+h))
        x,u=([Q(v) for v in z['witness'][k]] for k in ('x','u'))
        assert len(box)==len(x) and len(u)==64*(len(x)-1)
        assert all(l<=v<=r for (l,r),v in zip(box,x))
        assert max(map(abs,u))<=Q(1,5)

        assert any(triple(box,*q)==Q(1,5) for q in combinations(range(len(x)),3))
        position=x[0]
        speed=x[1]-x[0]-sum(a*(127-2*i)/8192 for i,a in enumerate(u[:64]))
        for j,a in enumerate(u,1):
            position+=speed/64+a/8192
            speed+=a/64
            if j%64==0:assert position==x[j//64]
        totals[block,case]+=1
assert not opened
print(sorted(totals.items()))
