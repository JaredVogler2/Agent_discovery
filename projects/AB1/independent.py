"""Null vector of the rectangular moment matrix via Vandermonde minors."""
import csv
from mpmath import mp
mp.dps=95
cases={r['parameter']:r['values'].split() for r in csv.DictReader(open('design.csv'))}
for n in map(int,cases['n']):
    ratios=[]
    for d in map(mp.mpf,cases['d']):
        if n==2:
            x=[0,d,min(1,d+mp.mpf('.5')),1+d]
            cap=1/(1+2*d)**2 if d<=.5 else (1-d)/2
        else:
            x=[0]+[d+(1-d)*mp.sin(mp.pi*i/(2*n))**2 for i in range(n+1)]
            cap=2/(1+mp.chebyt(n,(1+d)/(1-d)))
        v=[mp.fprod(x[j]-x[i] for j in range(len(x)) for i in range(j)
                    if j!=k and i!=k) for k in range(len(x))]
        assert min(v)>0
        scale=sum(v[::2])
        w=[(-1)**i*a/scale for i,a in enumerate(v)]
        assert max(abs(mp.fdot(w,[t**p for t in x])) for p in range(n+1))<mp.mpf('1e-80')
        assert abs(w[0]-cap)<mp.mpf('1e-80') and -w[1]>=cap-mp.mpf('1e-80')
        ratios.append(-w[1]/cap)
    print(n,len(ratios),'verified, smallest late/early atom ratio',mp.nstr(min(ratios),16))
