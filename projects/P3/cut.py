"""Exact dispatch by density-sorted cuts, with exhaustive subset cross-check."""
from itertools import product
from fractions import Fraction as F
from functools import cache

sun=[F(i,100) for i in [10,25,45,65,80,95]]*2   # order irrelevant
H=12

def cut(A,D,G,M,C,R,E,branches,exhaust=False):
    branches=sorted(((a,r) for a,r in branches if a),key=lambda v:-v[1])
    assert sum(a for a,r in branches)==A
    assert sum(a*r for a,r in branches)==M
    n=len(branches)
    p=[D*f/A for f in sun]
    k=[min(1,x)*A-min(G,x*A) for x in p]
    b=[min(E,H*R)*a*r/M for a,r in branches]
    u=[[a*min(x,C*r/M) for x in p] for a,r in branches]
    f=[[min(a*max(x-1,0),c) for x,c in zip(p,row)] for (a,r),row in zip(branches,u)]
    def capacity(J):
        return sum(v for i,v in enumerate(b) if i not in J)+sum(
            min(sum(u[i][t] for i in J),slack+sum(f[i][t] for i in J))
            for t,slack in enumerate(k))
    value=min(capacity(range(j)) for j in range(n+1))
    if exhaust:
        allcuts=min(capacity([i for i,v in enumerate(mask) if v]) for mask in product([0,1],repeat=n))
        assert value==allcuts
    return min(H*G,value)

@cache
def bounds(A,D,G,M,C,R,E,l):
    rho=M/A
    full=(rho-l)/(1-l)
    args=A,D,G,M,C,R,E
    low=cut(*args,[(A*full,F(1)),(A*(1-full),l)])
    high=cut(*args,[(A,rho)])
    def formula(w):
        return min(E,H*min(G,R),sum(min(C,w*x,w*x+max(0,(1-w))*min(A,x)-min(G,A,x)) for x in (D*f for f in sun)))
    assert high==formula(1)
    if l==0:assert low==formula(rho)
    assert rho*high<=low<=high
    return low,high

def cases():
    A=F(6)
    for raw in product(range(5),repeat=3):
        if not any(raw):continue
        rates=[F(i,4) for i in raw]
        M=sum(i*r for i,r in enumerate(rates,1))
        rho=M/A
        for d,g,variant,half in product([10,13,20],[6,8,10],range(2),range(2)):
            C,R,E=(M/2,M*3/4,M*5/4) if variant else (M,M,4*M)
            args=A,A*d/10,A*g/10,M,C,R,E
            branches=[(i,(r+rho)/2 if half else r) for i,r in enumerate(rates,1)]
            low,high=bounds(*args,rho/2 if half else 0)
            actual=cut(*args,branches,True)
            assert low<=actual<=high
            yield (*raw,d,g,variant,half,low,actual,high)

if __name__=='__main__':
    rows=list(cases())
    assert len(rows)==4464
    print('first',*rows[0])
    print('cases',len(rows))
    for half in (0,1):
        sub=[r for r in rows if r[6]==half]
        print('floor flag',half,'strictly inside',sum(a<b<c for *_,a,b,c in sub))

