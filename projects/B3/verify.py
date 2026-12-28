"""Post-run directed interval checks of decimal endpoint accuracy."""
import csv
from fractions import Fraction as Q
from mpmath import iv
from decay import quantize
iv.dps=60
eps=iv.mpf('1e-10')

def check(t,r,band,inside):
    # Evaluate interval enclosures without selecting an approximate active pair.
    n,rows=t
    z=iv.exp(iv.log(2)*r/n)
    d=[[z**v for v in row] for row in rows]
    lows=[(iv.mpf(200)/101)**2 if band else iv.mpf(4)]
    highs=[(iv.mpf(200)/99)**2 if band else iv.mpf(4)]
    caps=[]
    for i,(x,X,y,Y) in enumerate(d):
        caps.append((Y-1)/(x-1))
        for u,U,v,V in d[i+1:]:
            lows.append((v-Y)/(U-x))
            highs.append((V-y)/(u-X))
    if inside is None:
        assert all(l<c for l in lows for c in caps)
        return
    if inside:
        assert all(l<=u for l in lows for u in highs) and all(l<c for l in lows for c in caps)
    else:
        assert any(l>u for l in lows for u in highs) or any(l>=c for l in lows for c in caps)

with open('endpoints.csv') as f:
    count=0
    for row in csv.DictReader(f):
        h=Q(row['h'])
        n,j,b=[int(row[k]) for k in ('ticks','anchor_radius_ticks','gain_band')]
        l=iv.mpf(row['left'])
        r=iv.mpf(row['right'])
        if not h and not j:
            for edge,base in ((l,101),(r,99)):
                exact=iv.log(iv.mpf(200)/base)/iv.log(2) if b else iv.mpf(1)
                assert abs(edge-exact)<eps
        else:
            windows=n,quantize(h,n,j)
            for edge,step in ((l,eps),(r,-eps)):
                check(windows,edge-step,b,False)
                check(windows,edge+step,b,True)
                check(windows,edge+iv.mpf([-1,1])*eps,b,None)
        count+=2
assert count==96
print('verified endpoints',count)
