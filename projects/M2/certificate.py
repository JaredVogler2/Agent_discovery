"""Exact response envelope and adversarial energy certificate for M2."""
from itertools import accumulate
from fractions import Fraction

def prepare(p,P,C,H,D):
    assert H>=1 and D>=1 and len(p)>=2*H+D
    assert all(abs(v)<=P for v in p)
    assert all(abs(x-y)<=C for x,y in zip(p,p[1:]))
    S=list(accumulate(p[1:],initial=0))
    suffix=list(reversed(list(accumulate(reversed(S),max))))
    M=2*H+D-2
    cap=None
    B=[suffix[0]]+[None]*M
    for a in range(len(p)-M-1):
        s=a+H
        e=s+D-1
        b=e+H
        limit=min(P-max(p[s:e+1]),H*C+p[a]-p[s],H*C+p[b]-p[e])
        cap=limit if cap is None else min(limit,cap)
        # ub[j] is the best intercept from selecting j hinges to date.
        # Plateau terms also use the hinge identity as R is nonnegative.
        ub=[0]
        for t in range(a+1,b):
            slack=(C*(s-t)+p[t]-p[s] if t<s else
                   C*(t-e)+p[t]-p[e] if t>e else 0)
            assert slack>=0
            ub.append(ub[-1]-slack)
            for j in range(len(ub)-2,0,-1):
                ub[j]=max(ub[j],ub[j-1]-slack)
            draw=suffix[t] if t==b-1 else S[t]
            for j,x in enumerate(ub):
                if B[j] is None or draw+x>B[j]:
                    B[j]=draw+x
    assert cap is not None and cap>=0
    return cap,B

def query(profile,R):
    cap,B=profile
    if R<0 or R>cap:
        return None
    return max(x+j*R for j,x in enumerate(B))

def controls(p,H,D,R):
    S=list(accumulate(p[1:],initial=0))
    return max(S),max(x+R*min(D,max(0,t-H+1)) for t,x in enumerate(S))

def probes(profile):
    cap,B=profile
    pts={Fraction(0),Fraction(cap)}
    for j,c in enumerate(B):
        for i,d in enumerate(B[:j]):
            x=Fraction(d-c,j-i)
            if 0<x<cap:
                pts.add(x)
    p=sorted(pts)
    return sorted(pts|{(a+b)/2 for a,b in zip(p,p[1:])}|{cap+Fraction(1,3)})
