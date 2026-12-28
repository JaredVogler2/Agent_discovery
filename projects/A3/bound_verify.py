"""Independent checks from the three release tables and bound plan only."""
from fractions import Fraction as F
from pathlib import Path
from csv import reader
from math import sqrt

def data(file):
    return list(reader(Path(__file__).with_name(file).open()))[1:]

def code(x,n,rule):
    q,r=divmod(100*x,n)
    if 2*r==n:
        return {'up':q+1,'even':q+q%2,'exclude':None}[rule]
    return q+(2*r>n)
R=F(1357,1253)
c=(R-1/R)/2
print(float(c),float((F(49,25)/c)**2))
assert len(data('cells.csv'))==303
for rule,k,*observed in data('cells.csv'):
    k=int(k)
    if not 10<=k<=90:
        assert observed==['']*5
        continue
    x,y=max(20,2*k-1),min(180,2*k+1)
    vals=[i*(200-i) for i in range(x,y+1)]
    ratio=F(max(vals),min(vals))
    assert ratio<=R
    assert observed==list(map(str,[x,y,int(code(x,200,rule)==k),int(code(y,200,rule)==k),ratio]))
assert len(data('integer-cells.csv'))==3000
for rule,n,observed in data('integer-cells.csv'):
    n=int(n)
    groups={}
    for a in range((n+9)//10,9*n//10+1):
        j=code(a,n,rule)
        if j is not None:groups.setdefault(j,[]).append(a*(n-a))
    ratio=max((F(max(g),min(g)) for g in groups.values()),default=None)
    assert observed==('' if ratio is None else str(ratio))
    assert ratio is None or ratio<=R
assert len(data('bound.csv'))==28
for row in data('bound.csv'):
    equal,m,world,*p=map(int,row[:9])
    N=10**m
    M=int(N*R)-40
    weights=[]
    effects=[]
    for i,(n,a,b) in enumerate([p[:3],p[3:]]):
        h=[M,N][i]
        assert n==h*(N if equal else 1)
        assert a-b==(-1)**i*(h if equal else 1)
        assert code(a,n,'exclude')==code(b,n,'exclude')==11
        if world==i:assert min(a,b)==21*n//200+1
        else:assert max(a,b)==(23*n-1)//200
        effects.append(F(a-b,n))
        weights.append(F(n**3,a*(n-a)+b*(n-b)))
    W=sum(weights)
    T=sum(x*y for x,y in zip(weights,effects))/W
    Q=weights[0]*weights[1]*(effects[0]-effects[1])**2/W
    z=T*T*W/Q
    assert [T,W,Q,z]==list(map(F,row[9:]))
    assert T*(-1)**world>0 and z<c*c
    if m==9:print(equal,world,sqrt(z)/float(c))
