"""Check rational profile constraints and an independent field integral."""
import csv
from fractions import Fraction as F
from independent import integrate,np

with open('witnesses.csv') as f:
    rows=list(csv.DictReader(f))
assert [int(r['tenths_m']) for r in rows]==list(range(121))
for key in ['R4','R2','R4mono']:
    y=[F(r[key]) for r in rows]
    assert min(y)==0 and y[-1]==0
    volume=0
    for j,(a,b) in enumerate(zip(y,y[1:])):
        assert abs(b-a)<=F(18,1000)
        if key=='R4mono':assert b<=a
        # Simpson is exact for radius times linear interpolant.
        volume+=(j*a+(2*j+1)*(a+b)+(j+1)*b)/600
    assert volume==24
    for c in (range(10,120,20) if key=='R2' else range(20,120,40)):
        for j in (c-1,c,c+1):
            assert y[j]==1-F(j,120)
    v=np.array(y,float)
    print(key,integrate(3072,lambda r:np.interp(r,np.arange(121)/10,v),.18))
