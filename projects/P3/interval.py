"""Check normalized solar profile and a deliberately different day."""
from fractions import Fraction as F
import csv
from cut import sun
from collections import Counter
q=F(3,5)
theta=F(4,5)
def score(p):
    return sum(min(1,x) for x in p)/len(p)
for a in sorted(set(sun)):
    d=max(F(20,19),q/a)
    if any(x<a and x*d>q for x in sun):continue
    tail=[d*x for x in sun if x>=a]
    print('tail',a,d,score(tail))
    assert score(tail)>theta
with open('ratings.csv') as f:
    rows={r['plant']:F(r['D'])/F(r['A']) for r in csv.DictReader(f)
          if r['year']=='2025' and r['coupling']=='DC Tightly Coupled'}
with open('caps.csv') as f:
    result=Counter((rows[r['plant']]>F(20,19),int(r['components'])) for r in csv.DictReader(f))
print('coverage',sorted(result.items()))
assert sum(result.values())==48 and all(x>F(20,19) for x in rows.values())
p=[F(7,10)]*3+[F(101,100)]
rho=C=R=F(1,20)
E=F(1,4)
for g in (q,theta,F(1)):
    def value(w):
        return min(E,12*min(g,R),sum(min(C,w*x,w*x+(1-w)*min(1,x)-min(x,g)) for x in p))
    low,high=value(rho),value(1)
    print('alternative',g,low,high)
    assert (low<=theta*high)==(g!=theta) and high>0

