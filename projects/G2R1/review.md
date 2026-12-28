# G2R1 independent assessment · 2026-12-28 UTC

I read only protocol.md and raw.csv before this review.

## Proof

Use the identity expressing a Gram determinant as a sum of squared minors. With columns (1,time,season), the residual information at unit contrast equals the sum of squared three-row determinants divided by the sum of squared two-row determinants for (1,time). The denominator is positive for every retained set here. A same-season triple contributes zero. A mixed triple contributes the squared time difference between the two rows from the same season. If W is the sum of squared deviations about the two separate season means and δ is the difference of those means, the numerator is uvW. The denominator is (u+v)W+uvδ² by the within/between decomposition. Thus for k<Y the reciprocal information is 1/u + 1/v + δ²/W. The nonzero contrast enters as a multiplicative square in the information.

Within each season, every pair of retained indices i<j in sorted order is separated by at least j−i. Summing squared separations and dividing by the number in the season yields the claimed minimum H for W. The group means independently attain their outermost values using consecutive prefixes or suffixes. Consequently δ lies between h−k/2 and h+k/2. The stated prefix/suffix arrangement maximizes its absolute value and simultaneously minimizes W. No assumption of randomness of lost visits is needed.

For fixed n=u+v and p=uv the worst reciprocal at an allocation is

    n/p + 12(h+k/2)² / (n³−n−3np).

Both summands are convex functions of p on the feasible interval for k<Y since their affine denominators are positive throughout. A maximum lies at an extreme p, namely all deletions in one season or the closest split. At k=Y a whole season may be absent so the information can vanish. Other allocations at k=Y need not vanish. At Y=2, k=2 the two distinct times guarantee an exact linear fit for every response, including when u=v=1.

## Independent enumeration

The code below implements the squared-minor calculation over all surviving sets. It compares integer ratios by cross multiplication, using the hypothesized formula only after each direct search. The scheduling sensitivity uses Newton iteration for the eccentric anomaly and searches every allocation at each eligible date spacing. Run in projects/G2R1 with Python 3.

```python
from fractions import Fraction as Q
from itertools import combinations
from math import comb,pi,sin,cos,sqrt
import csv

def samples(y,u):
    for a in combinations(range(y),u):
        yield a, sum((4*(i-j))**2 for i,j in combinations(a,2)), sum(a), sum(i*i for i in a)

def ratio(a,b,q):
    u,v = len(a[0]), len(b[0])
    # Cross-season squared time differences, times measured in quarter years.
    cross = 16*(v*a[3]+u*b[3]-2*a[2]*b[2])+8*q*(u*b[2]-v*a[2])+q*q*u*v
    return v*a[1]+u*b[1], a[1]+b[1]+cross

table = {}
with open('raw.csv') as f:
    for row in csv.DictReader(f):
        key = tuple(int(row[i]) for i in ('Y','quarters','k','u','v'))
        assert key not in table
        table[key]=row
print('Rows',len(table))
tested = 0
heuristics = [0,0]
for y in range(2,10):
    choices = [list(samples(y,u)) for u in range(y+1)]
    for q in [1,2,3]:
        for k in range(y+1):
            scores = []
            for u in range(y-k,y+1):
                v = 2*y-k-u
                row = table.pop((y,q,k,u,v))
                assert int(row['subsets'])==comb(y,u)*comb(y,v)
                best,den = 10**9,1
                for a in choices[u]:
                    for b in choices[v]:
                        p,t = ratio(a,b,q)
                        tested+=1
                        if p*den<best*t:
                            best,den=p,t
                value = Q(best,den)
                assert value==Q(row['minimum'])
                def selected(size,field):
                    return next(a for a in choices[size] if a[0]==tuple(map(int,row[field].split())))
                assert Q(*ratio(selected(u,'early_years'),selected(v,'late_years'),q))==value
                assert Q(*ratio(choices[u][0],choices[v][-1],q))==value
                if k<y:
                    W = Q(u**3-u+v**3-v,12)
                    assert value==1/(Q(1,u)+Q(1,v)+Q(q+2*k,4)**2/W)
                scores.append(value)
            assert min(scores)==min(scores[0],scores[k//2])
            assert (min(scores)>0)==(k<y)
            if q==2 and k<y:
                heuristics[0]+=scores[0]>min(scores)
                heuristics[1]+=scores[k//2]>min(scores)
assert not table
print('Subsets and half-year heuristic losses',tested,heuristics)

def score(y,k,h,e):
    a = pi*h
    for _ in range(10):
        a -= (a-e*sin(a)-pi*h)/(1-e*cos(a))
    worst = float('inf')
    for u in range(y-k,y+1):
        v = 2*y-k-u
        w = (u**3-u+v**3-v)/12
        worst = min(worst,(1-e*e)*(2*sin(a))**2/(1/u+1/v+(h+k/2)**2/w))
    return worst

for e in [0,.0167]:
    options=[d/365 for d in range(120,183)]+[.5]
    gains=[]
    for y in range(2,13):
        for k in sorted({0,1,y-1}):
            values=[score(y,k,h,e) for h in options]
            winner=next(i for i,v in enumerate(values) if v>=max(values)-1e-10)
            if k>0:
                gains.append((values[winner]/values[-1]-1,y,k,options[winner]))
    print('Eccentricity, largest gain among positive k',e,max(gains))
```

All 648 rows and 623,571 subset evaluations agreed. For h=1/2 and k<Y the single-season heuristic failed strictly in 19 cases and the near-even heuristic in nine. In the separate scheduling calculation the largest relative gains over half-year spacing for positive k occurred at Y=2,k=1, with 161 days giving 3.368% on the circular projection and 160 days giving 4.021% on the specified ellipse. I did not inspect a separate scheduling output.

Two caveats matter for translation. For Y=2,k=1 the model is just identified, so estimating measurement variance from residuals is impossible. Also the result assumes the two parallax factors repeat annually and signed scalar errors have equal independent variance. Real visibility restrictions, orbital geometry, correlated epochs or jointly solved coordinates may change the optimum. The mathematical endpoint reduction is sound under the protocol. I have not established novelty.
