"""Direct tangent quotient and bisection in the registered regular chamber."""
import math,csv
from collections import Counter

def f(a,b):
    q=math.tan(math.radians(b)/2)/math.tan(math.radians(a)/2)
    return 2*math.atanh(q)

counts=Counter()
for r in csv.DictReader(open('cases.csv')):
    a,b=[[float(r[p+str(i)]) for i in range(1,5)] for p in ('alpha','beta')]
    s=[1 if v=='S' else -1 for v in r['mode']]
    limit=min(min(y,x-y,180-x-y) for x,y in zip(a,b))/4
    def total(t):
        return sum(d*f(x if d==1 else 180-x,y+2*d*t) for x,y,d in zip(a,b,s))
    if abs(total(0))<1e-12:
        counts[r['family'],'zero']+=1
        continue
    lo,hi=-limit,limit
    if total(lo)>=-1e-12 or total(hi)<=1e-12:
        counts[r['family'],'outside']+=1
        continue
    for _ in range(55):
        mid=(lo+hi)/2
        if total(mid)>0:hi=mid
        else:lo=mid
    counts[r['family'],'inside']+=1
    if r['family']=='sharp':
        assert abs(mid-float(r['epsilon'])/2)<1e-10
    if r['family']=='lower':
        print(r['epsilon'],round(float(r['epsilon'])/(2*abs(mid)),8))
print(sorted(counts.items()))
