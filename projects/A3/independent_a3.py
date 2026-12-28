"""Independent integer generation. Minimize added control weight once per n."""
from pathlib import Path
from math import isqrt
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import csv

base=Path(__file__).resolve().parent
raw={(int(n),k,int(w),int(i)):(int(a),int(b)) for n,k,w,i,a,b in list(csv.reader((base/'raw.csv').open()))[1:]}
best={'max':(0,None),'stable':(0,None)}
def V(p):
    return sum(x*(n-x) for x in p)
def pct(i):
    return (200*i+n)//(2*n)
def se(p):
    return (isqrt(4000000*V(p)//n**3)+1)//2
def verify(n):
    valid={i for i in range(n) if n<=10*i<=9*n and 200*i%(2*n)!=n}
    pairs=[(x,y) for x,y in product(sorted(valid),repeat=2) if n<=20*(x-y)<=5*n]
    by=defaultdict(list)
    swaps=[]
    for p in pairs:
        a,b=p
        by[F(V(p),a-b)].append(p)
        q=a+1,b+1
        if set(q)<=valid and list(map(pct,p))==list(map(pct,q)) and V(p)!=V(q):
            swaps.append((a-b,b,se(p)==se(q)))
    ctl=[(a,b,d,c) for values in by.values() for (a,b),(c,d) in product(values,repeat=2) if a-b!=c-d]
    return valid,swaps,ctl

def W(p):return F(n**3,V(p))
def margin(row):
    return sum(W(p)*(p[0]-p[1])/n for p in row)/sum(map(W,row))
def records(r,x,ctl):
    a,b,c,d=ctl
    return [(x+r,x),(x+1,x+1+r),(a,b),(c,d)]
def detail(row):
    candidates=[]
    for a,b in row:
        candidates.append([(c,d) for c,d in product(valid,repeat=2) if c-d==a-b and pct(c)==pct(a) and pct(d)==pct(b) and any(abs(x-y)==abs(a-b) and V((x,y))==V((c,d)) for x,y in row)])
    def key(t):
        return tuple(map(sum,zip(*t))),sorted((abs(a-b),V((a,b))) for a,b in t)
    tests=list(product(*candidates))
    full=[t for t in tests if key(t)==key(row) and abs(margin(t))==abs(margin(row))]
    stable=[t for t in full if list(map(se,t))==list(map(se,row))]
    for name,cases in zip(['outer','full','SE'],[tests,full,stable]):
        values=list(map(margin,cases))
        print(n,name,len(cases),float(min(values)),float(max(values)))
    w=sum(map(W,row))
    m=margin(row)
    q=sum(W(p)*(F(p[0]-p[1],n)-m)**2 for p in row)
    print('scale,Q',1+F(49,25)**2//(m*m*w),float(q))
totals=[0]*5
for row in list(csv.reader((base/'grid.csv').open()))[1:]:
    n,*expected=map(int,row)
    valid,swaps,ctl=verify(n)
    a,b,c=len(swaps),len(ctl),sum(z for _,_,z in swaps) if ctl else 0
    actual=[a,b,c,a*b,c*b]
    assert actual==expected,(n,actual,expected)
    totals=[x+y for x,y in zip(totals,actual)]
    if not a*b:continue
    light=min(ctl,key=lambda p:(W(p[:2])+W(p[2:]),p))
    for k in ['first','max','stable']:
        if k=='first':r,x,_=min(swaps)
        else:
            r,x,_=min((s for s in swaps if k=='max' or s[2]),key=lambda s:(-abs(margin(records(*s[:2],light))),s))
        t=records(r,x,min(ctl) if k=='first' else light)
        assert [raw[n,k,0,i] for i in range(4)]==t
        assert [raw[n,k,1,i] for i in range(4)]==[(x+r+1,x+1),(x,x+r),*t[2:]]
        if k=='first' and n==min(v[0] for v in raw):detail(t)
        if k!='first' and abs(margin(t))>best[k][0]:best[k]=(abs(margin(t)),(n,t))
print('totals',totals,'viable',len(set(v[0] for v in raw)))
for k,(value,(n,t)) in best.items():
    valid,_,_=verify(n)
    print(k,n,t,value)
    detail(t)
