"""Grid LP, exact and high-precision tests of activation distributions."""
from core import Q,mp,gaps,orders,fmt,spec,exact,emit,witness,bound,moment
import numpy as np
from scipy.optimize import linprog


def solve(n,d,m,extra=None):
    # Use a bounded polynomial basis common to the two intervals.
    sets=[]
    for i in range(2):
        v=np.linspace(i*float(d),1+i*float(d),m+1)
        if extra:
            v=np.unique(np.r_[v,[float(x) for x,p in extra[i]]])
        sets.append(v)
    x,y=sets
    L=len(x)+len(y)+1
    c=np.zeros(L)
    c[-1]=-1
    A=np.zeros((2,L))
    A[0,0]=A[1,len(x)]=-1
    A[:,-1]=1
    E=np.zeros((n+2,L))
    E[0,:len(x)]=1
    E[1,len(x):-1]=1
    T=np.polynomial.chebyshev.chebvander(2*np.r_[x,y]/(1+float(d))-1,n)
    E[2:,:-1]=T[:,1:].T
    E[2:,len(x):-1]*=-1
    fit=linprog(c,A_ub=A,b_ub=np.zeros(2),A_eq=E,b_eq=np.r_[1,1,np.zeros(n)],
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    if not fit.success: return None,fit.status,np.linalg.cond(E)
    return -fit.fun,fit.status,np.linalg.cond(E)


def main():
    data,rows,ticks=[],[],[]
    for n in orders:
        for d in gaps:
            P,R=witness(n,d)
            target=bound(n,d)
            err=max(abs(moment(P,j)-moment(R,j)) for j in range(n+1))
            if n<=3:
                assert err==0 and P[0][1]==target
            else:
                assert err<mp.mpf('1e-50') and abs(P[0][1]-exact(target))<mp.mpf('1e-50')
            assert exact(R[0][1])>=exact(target)
            for i,W in enumerate((P,R)):
                for x,p in W: data.append([n,str(d),i,str(x) if n<=3 else fmt(x),str(p) if n<=3 else fmt(p)])
            for m,extra in [(120,None),(600,None),(600,(P,R))]:
                v,status,cond=solve(n,d,m,extra)
                delta=v-float(target) if v is not None else None
                rows.append([n,str(d),m,int(bool(extra)),fmt(target),fmt(err),v,status,delta,cond])
                if n<=3 and extra: assert status==0 and abs(delta)<1e-7
        for eta in map(Q,spec['eta']):
            lo,hi=mp.mpf(0),mp.mpf(1)
            for _ in range(230):
                mid=(lo+hi)/2
                if bound(n,mid)>=exact(eta): lo=mid
                else: hi=mid
            ticks.append([n,str(eta),fmt(lo)])
    emit('witness','n d world location mass',data)
    emit('grid','n d intervals augmented eta moment_error optimum status diff condition',rows)
    emit('gaps','n eta max_gap',ticks)


if __name__=='__main__': main()
