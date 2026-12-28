"""A distinct interpolation bound and explicit displacement/strain examples."""
from mpmath import mp
import csv
mp.dps=60
pairs=[(int(r['p']),int(r['q'])) for r in csv.DictReader(open('inputs.csv'))]
assert pairs[0]==(1,1) and pairs[-2][1]<10**6<=pairs[-1][1]
for p,q in pairs:
    assert abs(p*p-2*q*q)==1
    assert abs(q*mp.sqrt(2)-p)*q<mp.mpf('.42')
def estimates(j):
    eps=mp.mpf(10)**(-j)
    upper=[]
    lower=[]
    for p,q in pairs:
        if q>=5:
            M=(2*(p+q+2)+1+1/mp.sqrt(2))*eps+(mp.mpf('1.84')/q)**2/4
            h=min(mp.mpf('.25'),mp.sqrt(2*M))
            upper.append((M,2*M/h+h))
        k=2*mp.pi*q
        jump=2*abs(mp.sin(mp.pi/(p+q*mp.sqrt(2))))
        amp=min(1/(k*k),1/(2*k),eps/jump)
        lower.append((mp.sqrt(2)*amp,2*amp*k))
    for a in (0,1):
        lo=max(t[a] for t in lower)
        hi=min(t[a] for t in upper)
        assert 0<lo<=hi
        print(j,'MA'[a],mp.nstr(lo,12),mp.nstr(hi,12))
for j in range(3,16,3):estimates(j)
