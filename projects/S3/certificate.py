"""Post-analysis exact verification for the registered continuous test."""
from math import isqrt
from functools import cache

N=512
D=10**24
centers=(-8,-7,-6,-3,0,4,5,7,8)
assert sum(centers)==0
assert sum(1<<(j+8) for j in centers)==110887

def ceiling(a,b):
    return -(-a//b)

@cache
def pulse(p,q,d):
    # Enclose D*(p/q)^((d/N)^2) with integer endpoints.
    n,r=divmod(d*d,N*N)
    lo,hi=D*p**n//q**n,ceiling(D*p**n,q**n)
    a,b=D*p//q,ceiling(D*p,q)
    den=N*N
    while den>1:
        den//=2
        a,b=isqrt(D*a),isqrt(D*b)+1
        if r&den:
            lo,hi=lo*a//D,ceiling(hi*b,D)
    return lo,hi

for p,q,t in [(1,2,-7*N),(9,10,3024)]:
    left,right=(0,8*N) if t<0 else (-8*N,0)
    lower=sum(pulse(p,q,abs(t-j*N))[0] for j in centers)
    upper=max(sum(pulse(p,q,max(0,h-j*N,j*N-h-1))[1] for j in centers)
              for h in range(left,right))
    assert lower>upper
    print(p,q,t,N,lower,upper,len(centers)*D)
