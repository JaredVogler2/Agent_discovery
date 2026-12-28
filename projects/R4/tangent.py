"""Continuous maximum bounds via tangent majorants."""
from fractions import Fraction as F
from itertools import product,combinations
import math

def step(prev,samples,k,c):
    lo,hi=prev
    factors=[(F(1),k)]
    if c:factors.append((F(0),k+1/c**2))
    def allow(x):
        return min(v-x*t for t,v in float_samples)-max((u+r*x*x)**2 for u,r in float_factors)
    float_samples=[tuple(map(float,z)) for z in samples]
    float_factors=[tuple(map(float,z)) for z in factors]
    left,right=0.,5.
    opt=lambda x:x+min(float(lo),allow(x)) if allow(x)>=0 else -1
    for _ in range(90):
        a=(left*2+right)/3
        b=(left+2*right)/3
        if opt(a)<opt(b): left=a
        else:right=b
    x=F(int(left*10**9),10**9)
    def slack(q):return min(v-q*t for t,v in samples)-max((u+r*q*q)**2 for u,r in factors)
    while x>0 and slack(x)<0:x-=F(1,10**9)
    assert slack(x)>=0
    lower=x+min(lo,slack(x))
    limit=F(5)
    lines=[(hi,F(1))]
    for (t,v),(u,r) in product(samples,factors):
        h=u+r*x*x
        slope=t+4*r*x*h
        intercept=v-h*h+4*r*x*x*h
        if slope:limit=min(limit,intercept/slope)
        lines.append((intercept,1-slope))
    vertices=[0,limit]
    for (a,b),(c,d) in combinations(lines,2):
        if b!=d and 0<=(c-a)/(b-d)<=limit:vertices.append((c-a)/(b-d))
    upper=max(min(a+b*w for a,b in lines) for w in vertices)
    assert upper>=lower
    return F(math.floor(10**10*lower),10**10),F(math.ceil(10**10*upper),10**10)

def bound(case,endpoints,capacity):
    V,a,b,k,c,d=case
    prev=F(0),F(0)
    for i in range(4):
        times=[F(i),F(i+1)]
        if not endpoints and i<d<i+1: times.append(d)
        samples=[(t-i,V+a*min(d,t)+b*max(0,t-d)) for t in times]
        prev=step(prev,samples,k,c if capacity else 0)
    return prev
out=[]
for values in product([15,25,40],[1,4],[12,20],[1,4],[8,15],[5,15,25,35]):
    case=tuple(F(v,10) for v in values)
    lo,hi=bound(case,True,True)
    L,H=bound(case,False,False)
    out.append((lo-H,hi-L,case,lo,hi,L,H))
print('cases',len(out),'above',sum(x>=F(1,50) for x,y,*_ in out),
      'undecided',sum(x<F(1,50)<=y for x,y,*_ in out))
print('max width',float(max(y-x for x,y,*_ in out)))
winner=max(out,key=lambda r:r[0])
print('max',winner)
print('competitive',sum(y>=winner[0] for x,y,*_ in out))

