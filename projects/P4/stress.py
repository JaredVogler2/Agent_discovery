"""Trace the four diagnostic rays and certify bounded LP results in milliseconds."""
from design import Q, matrix, pairs, schedule
from exact import verify
from scipy.optimize import linprog
import csv

def contrast(source,u,v):
    distances=[abs(x-source) for x in (30,0)]
    if v is None:
        return u*(distances[0]-distances[1])
    # Compare the squared terms to avoid any irrational square roots.
    heads=[(d*(u-v))**2>49*(u*u-v*v) for d in distances]
    assert heads==[source==-30]*2
    if heads[0]:
        assert all(d*d*(u*u-v*v)>49*v*v for d in distances)
    return (v if heads[0] else u)*(distances[0]-distances[1])

def signal(layered):
    u=Q(1,5)
    v=Q(4,25) if layered else None
    def cross(a,b,source=12):
        return contrast(source,a,b)-contrast(-30,a,b)
    c=cross(u,v)
    f=Q(101,100)
    g=cross(f*u,v*f if v else None)
    assert cross(u,v,-30)==0
    if layered:
        assert g==cross(u,v*Q(403,400))
    return 1000*abs(g-c)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def bounded(m,t,P,B,L,b):
    A=matrix(m,t)
    n=len(t)
    y=[int(P)]+[0]*(n-1)
    assert P==y[0]
    res=linprog([0]*(2*m)+[1],
        [r+[-1] for r in A]+[[-v for v in r]+[-1] for r in A],
        y+[-v for v in y],bounds=[(None,None)]*m+[(-2*B,2*B)]*m+[(0,None)],
        method='highs-ds', options={'primal_feasibility_tolerance':1e-10,
                                    'dual_feasibility_tolerance':1e-10})
    assert res.success, res.message
    def repair(z):
        return Q(float(z)).limit_denominator(10**8)
    # Any capped clocks give an upper bound, irrespective of numerical fit.
    x=list(map(repair,res.x[:-1]))
    x[m:]=[min(2*B,max(-2*B,d)) for d in x[m:]]
    hi=max(abs(dot(r,x)-v) for r,v in zip(A,y))
    # Repair one incident reference edge per vertex to force offset balance.
    marg=list(map(repair,res.ineqlin.marginals))
    w=[a-b for a,b in zip(marg[:n],marg[n:])]
    cols=list(zip(*A))
    edges=pairs(m)
    for i,r in enumerate(cols[:m]):
        w[edges.index((i+1,0))]-=dot(r,w)
    assert all(dot(r,w)==0 for r in cols[:m])
    lo=P*L
    if any(w):
        penalty=2*B*sum(abs(dot(r,w)) for r in cols[m:])
        lo=max(lo,(abs(dot(y,w))-penalty)/sum(map(abs,w)))
    assert lo<=hi
    if P*b<=2*B:
        assert lo==P*L
        hi=P*L
    assert hi-lo<=Q(1,100000),(m,t,P,B,lo,hi)
    return lo,hi

if __name__=='__main__':
    with open('stress.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow(['m','schedule','medium','P_ms','cap_ms_day','low_ms','high_ms','separated'])
        for m in range(2,17):
            for k in 'FRZ':
                t=schedule(m,k)
                L,b=verify(m,t)
                for layered in (False,True):
                    P=signal(layered)
                    for B in (0,1,10,100,'inf'):
                        if B==0: lo=hi=P/2
                        elif B=='inf': lo=hi=P*L
                        else: lo,hi=bounded(m,t,P,B,L,b)
                        label='yes' if lo>4 else ('no' if hi<=4 else '?')
                        writer.writerow([m,k,'layered' if layered else 'direct',P,B,lo,hi,label])
