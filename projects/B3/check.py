"""Independent detector-free feasibility via explicit elimination."""
import math
from itertools import product
import numpy as np

def fit(h,n,err,band):
    t=np.arange(1.,9.)
    s=np.log2(4*2**t-3*h)
    l=np.floor(s*n)/n
    u=np.ceil(s*n)/n
    a,b=(1/.505**2,1/.495**2) if band else (4.,4.)
    def test(z):
        # Subtract one in scaled coordinates. Physical intercept is strictly positive.
        x=np.expm1(math.log(2)*z*(t-err/n))
        y=np.expm1(math.log(2)*z*(t+err/n))
        v=np.expm1(math.log(2)*z*l)
        w=np.expm1(math.log(2)*z*u)
        # Need v_i-a*y_i <= w_j-a*x_j and w_j-a*x_j > 0.
        dx=y[:,None]-x
        dy=v[:,None]-w
        left=max(a,np.max(dy[dx>0]/dx[dx>0]))
        right=min(b,np.min(dy[dx<0]/dx[dx<0]))
        return left<=right+1e-13 and left<min(w/x) and np.all(dy[dx==0]<=0)
    if h==0 and not err:
        return math.log(a,4),math.log(b,4),True
    assert test(1.)
    def edge(bad):
        assert not test(bad)
        good=1.
        for _ in range(46):
            mid=(bad+good)/2
            if test(mid):good=mid
            else:bad=mid
        return good
    return edge(.2),edge(2),max(l-t-err/n)<=min(u-t+err/n)

for h,n,err,band in product([-.5,0,1/64,.5],[32,128,1024],[0,1],[0,1]):
    lo,hi,linear=fit(h,n,err,band)
    print(h,n,err,band,f'{lo:.9f}',f'{hi:.9f}',int(linear))

