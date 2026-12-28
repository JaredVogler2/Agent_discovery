"""Two harmonics and sharp one-sided flux, using rotated coordinates."""
import numpy as np
import clarabel
from scipy.sparse import csc_matrix
from numpy.linalg import norm, eigvalsh, eigh

def matrix(m1,m2):
    x,y=m1.real,m1.imag
    a,b=(1+m2.real)/2,m2.imag/2
    return np.array([[1,x,y],[x,a,b],[y,b,1-a]])

def chord(H):
    """Represent a rank <=2 moment matrix by the ends of a chord."""
    mass=H[0,0]
    if mass<=1.e-14:
        return []
    u=H[0,1:]/mass
    cov=H[1:,1:]/mass-np.outer(u,u)
    if 1-u@u<1.e-14:
        return [(mass,np.r_[1.,u/norm(u)])]
    e=eigh(cov)[1][:,-1]
    r=u@e
    s=np.sqrt(r*r+1-u@u)
    p,q=s-r,s+r
    return [(mass*q/(p+q),np.r_[1.,u+p*e]),(mass*p/(p+q),np.r_[1.,u-q*e])]

def interior(M):
    # Largest isotropic component, followed by a rank-deficient residual.
    D=np.diag(np.sqrt([1.,2.,2.]))
    eta=eigvalsh(D@M@D)[0]
    rem=M-eta*np.diag([1.,.5,.5])
    return np.array([eta*2/np.pi,0.,0.])+sum(p*abs(v[1])*v for p,v in chord(rem))

def atoms(M,h):
    c=M[:,1]
    J=np.array([1.,-1.,-1.])
    R=M.copy()
    parts=[]
    for v in [(c+h)/2,(c-h)/2]:
        assert v[1]>0
        base=np.outer(v,v)/v[1]
        R-=base
        parts.append((base,max(0,J@np.diag(base))))
    total=sum(w for _,w in parts)
    grazing=np.array([1.,0.,1.])
    ans=[]
    for base,w in parts:
        H=base+R*(w/total if total>0 else .5)
        if eigvalsh(H)[0]>1e-14:
            weight=1/(grazing@np.linalg.solve(H,grazing))
            ans.append((weight,grazing))
            H-=weight*np.outer(grazing,grazing)
        ans.extend(chord(H))
    return ans

def error(M,expected,pairs):
    actual=sum(p*np.outer(v,v) for p,v in pairs)
    power=sum(p*max(0,v[1]) for p,v in pairs)
    return max(abs(actual-M).max(),abs(power-expected),
               max(abs(v[1:]@v[1:]-1) for p,v in pairs),
               max(-p for p,v in pairs))

def solve(M,sign):
    # h=Lz, ||z||<=1. sign=1 for lower bound, -1 for upper.
    c=M[:,1]
    L=np.sqrt(c[1])*np.linalg.cholesky(M)
    A=np.vstack([np.zeros(3),-np.eye(3),-L,-L])
    b=np.r_[1.,0.,0.,0.,c,-c]
    q=sign*L[0]
    settings=clarabel.DefaultSettings()
    settings.verbose=False
    settings.tol_gap_abs=settings.tol_feas=settings.tol_gap_rel=1e-11
    cones=[clarabel.SecondOrderConeT(j) for j in (4,3,3)]
    solver=clarabel.DefaultSolver(csc_matrix((3,3)),q,csc_matrix(A),b,cones,settings)
    res=solver.solve()
    # A feasible dual cone multiplier bounds the objective even with a
    # stationarity residual: ||z||<=1 bounds the residual contribution.
    lam=np.array(res.z)
    for i,j in [(0,4),(4,7),(7,10)]:
        lam[i]=max(lam[i],norm(lam[i+1:j])+1e-14)
    exterior=-b@lam-norm(q+A.T@lam)
    raw=np.array(res.x)
    center=np.linalg.solve(L,interior(M))
    def candidate(t):
        z=raw+t*(center-raw)
        h=L@z
        a=h+c
        d=h-c
        slack=min(1-norm(z),a[0]-norm(a[1:]),d[0]-norm(d[1:]))
        return h,slack
    h,slack=candidate(0)
    if slack<1e-13:
        low,hi=0.,1.
        for _ in range(48):
            mid=(low+hi)/2
            if candidate(mid)[1]>1e-13:
                hi=mid
            else:
                low=mid
        h,slack=candidate(hi)
    assert slack>0
    val=(c[0]+h[0])/2
    gap=(sign*h[0]-exterior)/2
    witness=atoms(M,h)
    err=error(M,val,witness)
    return val,gap,err,witness,str(res.status)

def mem(m1,m2):
    p=(m1-m2*m1.conjugate())/(1-abs(m1)**2)
    r=m2-p*m1
    for n in (4096,16384,65536):
        theta=np.arange(n)*2*np.pi/n
        z=np.exp(1j*theta)
        prob=1/abs(1-p*z.conj()-r*z.conj()**2)**2
        prob/=prob.sum()
        err=max(abs((prob*z).sum()-m1),abs((prob*z*z).sum()-m2))
        if err<1e-9:
            break
    return (prob*np.maximum(0,z.real)).sum(),err
