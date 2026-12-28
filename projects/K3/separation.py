"""Check minimum squared residuals using integer Gram determinants."""
from itertools import combinations
from fractions import Fraction
from decimal import Decimal
import csv
from math import sqrt

stations='BOU BSL FRD FRN NEW TUC'.split()
coords={}
with open('dev_sources.csv') as f:
    for row in csv.DictReader(f):
        loc=tuple(round(Decimal(row[k])*10**6) for k in ('lon','lat'))
        assert coords.setdefault(row['site'],loc)==loc
edges=list(combinations(stations,2))
x,y=zip(*[(coords[i][0]-coords[j][0],coords[i][1]-coords[j][1]) for i,j in edges])
assert all((coords[i][0]-coords[j][0])*(coords[k][1]-coords[j][1]) !=
           (coords[k][0]-coords[j][0])*(coords[i][1]-coords[j][1])
           for i,j,k in combinations(stations,3))
signals=[(0,)*15]+[tuple(a*((s==i)-(s==j)) for i,j in edges)
                     for s in stations for a in (-2,-1,1,2)]
diffs=set()
for a,b in combinations(signals,2):
    d=tuple(i-j for i,j in zip(a,b))
    diffs.add(max(d,tuple(-v for v in d)))
assert all(any(d) for d in diffs)
def dot(v,w):
    return sum(i*j for i,j in zip(v,w))
xx,xy,yy=dot(x,x),dot(x,y),dot(y,y)
base=[(z,dot(z,z),dot(z,x),dot(z,y)) for z in sorted(diffs)]
for k in (0,1,2):
    raw,plane=1000,Fraction(1000)
    for omit in combinations(range(15),2*k):
        a,b,c=xx,xy,yy
        for i in omit:
            a-=x[i]**2
            b-=x[i]*y[i]
            c-=y[i]**2
        area=a*c-b*b
        assert area>0
        for z,h,u,v in base:
            for i in omit:
                h-=z[i]**2
                u-=z[i]*x[i]
                v-=z[i]*y[i]
            vol=area*h-a*v*v-c*u*u+2*b*u*v
            if vol*plane.denominator < area*plane.numerator:
                plane=Fraction(vol,area)
            raw=min(raw,h)
    assert plane>0
    print(k,raw,plane,sqrt(raw)/2,sqrt(plane)/2)
