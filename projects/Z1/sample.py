"""High precision checks of the actual factorizations on and off the sample grid."""
from certify import F,Q
from design import save
from mpmath import mp
from functools import lru_cache
import csv
mp.dps=60

def check(j,label,target,q,rational_amp):
    a=mp.mpf(rational_amp.numerator)/rational_amp.denominator
    amp=2*mp.pi*q*a
    assert amp<=.5
    if label!='rough':assert 2*mp.pi*q*amp<=1
    @lru_cache(None)
    def F1(x):
        return x+a*mp.sinpi(2*q*x)
    @lru_cache(None)
    def inverse(z):
        # Solve the monotone equation in its guaranteed bracket.
        left,right=z-a,z+a
        for _ in range(145):
            mid=(left+right)/2
            if F1(mid)>z:right=mid
            else:left=mid
        return (left+right)/2
    grid=[mp.mpf(i)/8 for i in range(-24,25)]
    special=[(mp.mpf(1)/(4*q),)*2,(mp.mpf(0),mp.mpf(1)/(2*q))]
    points=[(x,y) for x in grid for y in grid]+special
    M=mp.sqrt(2)*a
    A=2*amp
    def displacement(x,y):
        return mp.hypot(F1(x)-x,F1(y)-y)
    def strain(x,y):
        return amp*abs(mp.cospi(2*q*x)-mp.cospi(2*q*y))
    assert abs(displacement(*special[0])-M)<mp.mpf('1e-45')
    assert abs(strain(*special[1])-A)<mp.mpf('1e-45')
    gs=[x for x in grid if abs(x)<=1]
    gridM=max(displacement(x,x) for x in gs)
    gridA=max(strain(x,0) for x in gs)
    assert (gridM<M*mp.mpf('1e-30'))==(q%4==0)
    assert (gridA<A*mp.mpf('1e-30'))==(q%8==0)
    alt=mp.mpf('1.5') if label=='rational' else mp.sqrt(2)
    eps=mp.mpf(0) if label=='rational' else mp.mpf(10)**(-j)
    for key,T in [('id',lambda x,y:(x,y)),('R',lambda x,y:(-y,x)),
                  ('unit',lambda x,y:(x+1,y)),('second',lambda x,y:(x+alt,y))]:
        latent=raw=0
        count=0
        for x,y in points:
            X,Y=T(x,y)
            if max(abs(X),abs(Y))>3:continue
            U,V=T(F1(x),F1(y))
            latent=max(latent,mp.hypot(F1(X)-U,F1(Y)-V))
            raw=max(raw,mp.hypot(inverse(U)-X,inverse(V)-Y))
            count+=1
        assert latent<eps+mp.mpf('1e-36') and raw<2*eps+mp.mpf('1e-36')
        if key!='second':assert latent<mp.mpf('1e-40')
        yield [j,label,target,q,key,count,*[mp.nstr(v,12) for v in (latent,raw,gridA,A,gridM,M)]]

if __name__=='__main__':
    rows=list(check(0,'rational','both',8,1/(4*Q**2*8**2)))
    with open('examples.csv') as f:
        for r in csv.DictReader(f):
            rows.extend(check(int(r['j']),r['class'],r['measure'],int(r['q']),F(r['amplitude'])))
    save('sample','j class measure q view count max_latent max_raw grid_A A grid_M M',rows)
