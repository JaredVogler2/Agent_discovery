"""Integer enclosures on a periodic square. Radii in 1/Q m, depth in 1/H."""
from fractions import Fraction as F
from math import isqrt
import numpy as np

Q=10_000
H=10**8
R=12*Q
centers={'R4':range(2*Q,R,4*Q),'R2':range(Q,R,2*Q),'S':range(Q//2,R,Q),
         'one':range(Q//2,R,Q),'EA':[isqrt((12*j+6)*Q*Q) for j in range(12)]}

def envelope(layout,L=18,a=1000,err=0,mono=False):
    """L in hundredths, a in radial ticks, err in thousandths."""
    r=np.arange(R+1,dtype=np.int64)
    result=np.zeros_like(r)
    for d in centers[layout]:
        bias=F(a*a,4*d)
        level=1-F(d,R)-bias/R-F(err,1000)-F(L,100*Q)*bias
        if layout=='EA':
            level-=F(1,R)+F(L,100*Q)
        if mono:
            distance=np.maximum(0,r-d-a)+np.maximum(0,r-d+a)
        else:
            distance=2*np.maximum(abs(r-d),a)
        g=int(level*H//1)-(L*H//(200*Q))*distance
        result=np.maximum(result,g)
    assert result[-1]==0
    return result

def spline(f):
    """Downward rounding of a rational spline on 0.1 m knots."""
    vals=np.empty(R+1,dtype=np.int64)
    J=Q//10
    for i,(a,b) in enumerate(zip(f,f[1:])):
        a,b=int(a*H//1),int(b*H//1)
        vals[i*J:(i+1)*J]=(a*J+(b-a)*np.arange(J))//J
    vals[-1]=0
    assert f[-1]==0 and vals.max()<4*H and vals.min()>=0
    return vals

def geometry(n):
    # Reflection invariance permits exact quarter-square representation.
    assert n%4==0 and n<=4096
    t=(6*Q*(2*np.arange(n,dtype=np.int64)+1))**2
    dist=[]
    for x in (t[:n//2],t[n//2:][::-1]):
        for y in (t[:n//2],t[n//2:][::-1]):
            square=x[:,None]+y[None,:]
            k=np.floor(np.sqrt(square)/n).astype(np.int64)
            assert np.all((k*n)**2<=square) and np.all(((k+1)*n)**2>square)
            dist.append(np.minimum(k,R).astype(np.int32).ravel())
    return dist

def field(table,dist):
    return sum(table[k] for k in dist)

def certificate(table,dist,n,L):
    """Enclose DU by outward rounding to six decimals."""
    values=field(table,dist)
    k=len(values)//4
    values.partition(k-1)
    u=F(int(values[:k].sum()),k*H)
    delta=4*(L*(F(6*141422,100000*n)+F(1,Q))+F(2,H))
    lo=(u-delta)*3/F(314159266,10**8)
    hi=(u+delta)*3/F(314159265,10**8)
    return int(lo*10**6//1)/10**6,-int(-hi*10**6//1)/10**6
