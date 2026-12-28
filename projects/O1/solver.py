"""LP proposals with exact rational certificates, per six-hour time unit."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,pairwise
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import diags, hstack, vstack, eye, csr_matrix, kron

S=10**8 # position and proposed acceleration scale per degree
D=10**10 # arbitrary scale for dual multipliers

def triples(boxes):
    J=T=F(0)
    arg=()
    kept=[i for i,(l,h) in enumerate(boxes) if l is not None]
    for i,j,k in combinations(kept,3):
        a,b=j-i,k-j
        u,v,w=boxes[i],boxes[j],boxes[k]
        num=2*max(0,b*u[0]+a*w[0]-(a+b)*v[1],(a+b)*v[0]-b*u[1]-a*w[1])
        den=S*a*b*(a+b)
        if num*T.denominator>den*T.numerator:
            T=F(num,den)
            arg=(i,j,k)
        if a==b==1:J=max(J,F(num,den))
    return J,T,arg

def second(x):
    return [a-2*b+c for a,b,c in zip(x,x[1:],x[2:])]

def coeffs(y):
    return second([0,0,*y,0,0])

def support(y,continuous):
    if not continuous:return F(sum(map(abs,y)))
    total=F(0)
    for a,b in pairwise([0,*y,0]):
        total+=F(abs(a)+abs(b),2)
        if a*b<0:total-=F(abs(a*b),abs(a)+abs(b))
    return total

def dual(boxes,y,continuous):
    den=support(y,continuous)
    if not den:return F(0)
    num=0
    for c,(l,h) in zip(coeffs(y),boxes,strict=True):
        if c:num+=c*(l if c>0 else h)
    return F(num,S)/den

def weights(m):
    return [*range(1,2*m,2),*range(2*m-1,0,-2)]

def integrate(u,m):
    w=weights(m)
    return [sum(a*b for a,b in zip(w,u[i:i+2*m],strict=True))
            for i in range(0,len(u)-m,m)]

def repair(x,u,m):
    # Independent left and right hat contributions on each six-hour cell.
    assert m>=2 and m%2==0
    den=2*m*m
    residual=[0,*[a*den-b for a,b in zip(second(x),integrate(u,m),strict=True)],0]
    z=[]
    for i,(a,b) in enumerate(pairwise(residual)):
        z.extend(u[i*m+j]*2*den+(3*a-b if j<m//2 else 3*b-a) for j in range(m))
    return z,2*den*S

@lru_cache(maxsize=64)
def matrices(n,m):
    I=eye(n-2,format='csr')
    H=diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))
    if m:
        U=kron(diags([1.],[0],shape=(n-2,n-1)),np.arange(1,2*m,2)/(2*m*m))+kron(
            diags([1.],[1],shape=(n-2,n-1)),np.arange(2*m-1,0,-2)/(2*m*m))
    else:U=I
    q=U.shape[1]
    Aeq=hstack([H,-U,csr_matrix((n-2,1))],format='csr')
    Aub=hstack([csr_matrix((2*q,n)),vstack([eye(q),-eye(q)]),-np.ones((2*q,1))],format='csr')
    objective=np.zeros(n+q+1)
    objective[-1]=1
    return objective,Aeq,Aub,q

def propose(boxes,m):
    n=len(boxes)
    objective,Aeq,Aub,q=matrices(n,m)
    bounds=[(l/S,h/S) if l is not None else (None,None) for l,h in boxes]
    bounds+=[(None,None)]*q+[(0,None)]
    opt=linprog(objective,Aub,np.zeros(2*q),Aeq,np.zeros(n-2),bounds=bounds,
                method='highs',options={'dual_feasibility_tolerance':1e-9,
                                        'primal_feasibility_tolerance':1e-9})
    assert opt.success,opt.message
    y=[round(float(z)*D) for z in opt.eqlin.marginals]
    x=[round(float(z)*S) for z in opt.x[:n]]
    for i,(l,h) in enumerate(boxes):
        if l is None:
            # An unconstrained position needs a zero coefficient. Correct one unit entry.
            k=i if i<n-2 else i-2
            y[k]-=coeffs(y)[i]
            assert coeffs(y)[i]==0
        else:x[i]=min(h,max(l,x[i]))
    lower=dual(boxes,y,m>0)
    if lower<0:
        y=[-z for z in y]
        lower=dual(boxes,y,m>0)
    if lower<0:lower,y=F(0),[0]*(n-2)
    if m:
        u=[round(float(z)*S) for z in opt.x[n:-1]]
        z,scale=repair(x,u,m)
        assert integrate(z,m)==[a*2*m*m*(scale//S) for a in second(x)]
    else:z,scale=second(x),S
    upper=F(max(map(abs,z)),scale)
    assert 0<=lower<=upper
    assert all(l is None or l<=p<=h for (l,h),p in zip(boxes,x,strict=True))
    return lower,upper,dict(y=y,x=x,z=z,scale=scale)

def test(lo,hi,value):
    return 'yes' if lo>value else ('no' if hi<=value else 'open')

def solve(boxes):
    J,T,arg=triples(boxes)
    e,f,discrete=propose(boxes,0)
    e=max(e,T)
    assert J<=T<=e<=f and f-e<=F(1,10**5)
    for m in [8,16,32,64]:
        a,b,continuous=propose(boxes,m)
        a=max(a,e)
        assert a<=b
        flags=[test(a,b,F(1,5)),test(a,b,max(T+F(1,20),T*F(6,5))),
               test(a-f,b-e,F(1,20))]
        precise=b-a<=b/50+F(1,10**5)
        if precise and 'open' not in flags:break
    assert precise
    return [m,J,T,' '.join(map(str,arg)),e,f,a,b,*flags],dict(discrete=discrete,continuous=continuous)
