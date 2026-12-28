"""Exact separations using the complete-graph identity."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
import csv
from design import sites

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def center(x): return [v-F(sum(x),len(x)) for v in x]
with open('sources.csv') as f:
    positions={}
    for row in csv.DictReader(f):
        p=tuple(round(F(row[k]),6) for k in ('lon','lat'))
        assert positions.setdefault(row['site'],p)==p
x,y=[center(v) for v in zip(*(positions[s] for s in sites))]
xx,xy,yy=dot(x,x),dot(x,y),dot(y,y)
det=xx*yy-xy*xy
assert det>0
code=[('none',[0]*6)]+[(s+str(d),[d*int(i==j) for i in range(6)])
    for j,s in enumerate(sites) for d in (-2,-1,1,2)]
raw=[]
plane=[]
for (k,u),(l,v) in combinations(code,2):
    z=center([a-b for a,b in zip(u,v)])
    zx,zy=dot(z,x),dot(z,y)
    sq=6*dot(z,z)
    adj=6*(yy*zx*zx-2*xy*zx*zy+xx*zy*zy)/det
    raw.append((sq,k,l))
    plane.append((sq-adj,k,l))
for name,values in (('Raw',raw),('Plane',plane)):
    assert len(values)==300 and min(values)[0]>0
    a,b,c=min(values)
    print(name,'distance squared',a,'sample pair',b,c,'radius',format(sqrt(a)/2,'.10f'))
