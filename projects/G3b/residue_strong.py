"""Verify the stronger residue exclusion, without a common arc."""
from math import isqrt
from collections import Counter
bounds=Counter()
checks=Counter()
for k in range(2,50001):
    c=1+isqrt(4*k-1)
    p=c//2
    d=p*(c-p)-k
    strong=2*d<=p-1
    assert strong==all(2*(r*(c-r)-k)<=r-1 for r in range(1,c))
    if not strong: continue
    label='additional' if 3*d>p-1 else 'original'
    bounds[label]+=1
    if k>120: continue
    for h in range(1,31):
        for r in range(1,min(c,k+1)):
            # Necessary condition r*b >= h*(k+r)-e and b <= h*(c+1-r)-e-1.
            for e in range(h*(k+2-r)-2*h+1):
                cap=h*(c+1-r)-e-1
                if r*cap<h*(k+r)-e: break
                s=min((k-r)*(h-1),e)
                if r*cap<h*(k+r)-s: continue
                assert 2*e<h
                longest=max((t for t in range(2*h,cap+1)
                             if min(t%h,(-t)%h)<=e),default=0)
                assert longest<=h*(c-r)+e
                assert h*(k-r)+s+r*longest<2*h*k
                checks[label]+=1
assert checks['additional']>0
print('qualified k',dict(bounds))
print('integer exclusions',dict(checks))
