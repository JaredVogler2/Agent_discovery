"""Algebraic checks for the four-point contrast and the continuous-speed ambiguity witnesses."""
from design import F,sets
import csv

def enclose(q,n):
    # Use floating point only for a trial bracket. Check by exact integer powers.
    p=F(n,1000)
    a,b=p.numerator,p.denominator
    m=10**14
    r=round(float(q)**float(p)*m)
    low,high=r-1,r+1
    scale=q.denominator**a
    t=q.numerator**a*m**b
    assert low**b*scale<t<high**b*scale
    return F(low,m),F(high,m)

w=[F(-1,5),F(4,11),F(-3,10),F(3,22)]
x=sets['fixed']
assert sum(map(abs,w))==1
for j in range(3):assert sum(a*q**j for a,q in zip(w,x))==0
for n in [990,995,1005,1010]:
    terms=[sorted(a*v for v in enclose(q,n)) for a,q in zip(w,x)]
    lo,hi=map(sum,zip(*terms))
    gap=80*min(abs(lo),abs(hi))
    assert lo*hi>0 and gap>F(6,1000)
    print(n,'simple contrast lower bound',float(gap))

with open('bounds.csv') as f:
    for r in csv.DictReader(f):
        n=int(r['n1000'])
        if r['design']!='grid' or abs(n-1000)>4:continue
        c,a,d,e=[F(r[k]) for k in ('rho_diff','alt_scale','null_scale','inertia_diff')]
        assert abs(c)<=20 and 80<=a<=120 and 80<=d<=120 and abs(e)<=5
        upper=max(abs(c+a*y-d*q+e*q*q) for q in sets['grid'] for y in enclose(q,n))
        upper+=F(74,8*256**2)
        assert upper<F(6,1000)
        print(n,'continuous speed upper bound',float(upper))
