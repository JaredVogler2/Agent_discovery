"""Interval sign brackets for all single deletions in the follow-up."""
from mpmath import iv
iv.dps=60

def test(k,sign,omit):
    log2=iv.log(2)
    def eval_at(r):
        pts=[]
        for i in range(1,k+1):
            if i==omit: continue
            x=iv.exp(i*r*log2)
            y=iv.exp(r*(iv.log(4*2**i-iv.mpf(3)/2)+(sign*log2/10**6 if i==k else 0)))
            pts.append((x,y))
        (x,y),(u,v)=pts[:2]
        a=(v-y)/(u-x)
        b=y-a*x
        if k==3: return a-4,a,b
        w,z=pts[2]
        return (z-v)/(w-u)-a,a,b
    # Increasing adjacent slope or slope difference near nonlinear truth.
    L,R=99*10**12,101*10**12
    def value(i): return eval_at(iv.mpf(i)/10**14)[0]
    assert value(L)<0 and value(R)>0
    while R-L>2:
        m=(L+R)//2
        v=value(m)
        if v>0: R=m
        elif v<0: L=m
        else:
            L,R=m-1,m+1
            break
    assert value(L)<0 and value(R)>0
    _,a,b=eval_at(iv.mpf([L,R])/10**14)
    assert b>1-a
    if k==4:
        assert a*101**2>200**2 and a*99**2<200**2
    print(k,sign,omit,L,R)

for k in (3,4):
    for sign in (-1,1):
        for i in range(1,k+1):
            test(k,sign,i)
