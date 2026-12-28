"""Independent pointwise nonlinear optimization for the alternating margin.
No forward recursion or threshold root is used. This is a numerical local check.
"""
import numpy as np
from scipy.optimize import minimize

def optimize(k,power):
    # Decision vector has (2k−1) interior durations, (2k+1) holds and margin.
    m=2*k
    signs=np.array([-1,1]*k+[-1])
    def unpack(z):
        return np.r_[1.,z[:m-1],4.],z[m-1:-1],z[-1]
    def inequalities(z):
        d,h,r=unpack(z)
        # Duration increments are nonnegative by the two rate restrictions.
        return np.r_[signs*(h-2.5+np.sqrt(d))-r,-np.diff(h),
                     .5*np.diff(d)+np.diff(h),1-h[0]+h[-1]]
    def jac(z):
        d,h,r=unpack(z)
        D=np.zeros((m+1,len(z)))
        D[1:m,:m-1]=np.eye(m-1)
        W=np.zeros_like(D)
        W[:,m-1:-1]=np.eye(m+1)
        C=signs[:,None]*(W+D/(2*np.sqrt(d[:,None])))
        C[:,-1]=-1
        return np.vstack([C,-np.diff(W,axis=0),np.diff(W+.5*D,axis=0),W[-1]-W[0]])
    d0=1+3*np.linspace(0.,1.,m+1)**power
    z0=np.r_[d0[1:m],2.5-np.sqrt(d0),0.]
    cost=np.zeros_like(z0)
    cost[-1]=-1
    res=minimize(lambda z:z@cost,z0,jac=lambda z:cost,
                 bounds=[(1.,4.)]*(m-1)+[(0.,2.)]*(m+1)+[(0.,.5)],
                 method='SLSQP',constraints=dict(type='ineq',fun=inequalities,jac=jac),
                 options=dict(ftol=1e-12,maxiter=500))
    assert res.success,res.message
    d,h,r=unpack(res.x)
    assert min(np.diff(d))>0 and r>0
    violation=max(0.,-min(inequalities(res.x)))
    assert violation<1e-10
    return r,d,h,violation

if __name__=='__main__':
    for k in [1,2,3,5]:
        trials=[optimize(k,p) for p in [.5,1.,2.]]
        values=[u[0] for u in trials]
        assert np.ptp(values)<1e-10
        r,d,h,violation=trials[1]
        print(f'k={k} margin={r:.12f} three-start spread={np.ptp(values):.2e} worst violation={max(u[3] for u in trials):.2e}')
        print('durations',' '.join(f'{x:.10f}' for x in d))
        print('holds',' '.join(f'{x:.10f}' for x in h))
