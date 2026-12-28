"""Minimax fault signal separation via projected elliptic norms."""
import csv,math
import numpy as np
from itertools import combinations
from scipy.optimize import linprog

def read():
    with open('stations.csv') as f:
        src={r['code']:r for r in csv.DictReader(f)}
    with open('design.csv') as f:
        rows=list(csv.DictReader(f))
    result={}
    for design in ('peak','spread','near','all'):
        chosen=[r for r in rows if design=='all' or int(r[design])]
        codes=np.array([r['code'] for r in chosen])
        en=np.array([[float(r['E']),float(r['N'])] for r in chosen])
        ll=np.array([[float(src[i]['latitude']),(float(src[i]['longitude'])+180)%360-180] for i in codes])
        result[design]=codes,en,ll
    return result

def azimuthal(ll):
    lat,lon=np.radians(ll.T)
    a,b=np.radians([35.90,-120.43])
    d=lon-b
    E=np.cos(lat)*np.sin(d)
    N=np.cos(a)*np.sin(lat)-np.sin(a)*np.cos(lat)*np.cos(d)
    z=np.sin(a)*np.sin(lat)+np.cos(a)*np.cos(lat)*np.cos(d)
    r=np.hypot(E,N)
    return np.column_stack((E,N))*(6371*np.arctan2(r,z)/r)[:,None]

def system(network,frame,strike=320,offset=0,depth=(2,12),axes=(2,3),angle=0,geo=False):
    _,en,ll=network
    if geo:en=azimuthal(ll)
    E,N=en.T
    t=np.radians(strike)
    x=E*np.cos(t)-N*np.sin(t)-offset
    signal=((np.arctan(x/depth[0])-np.arctan(x/depth[1]))/np.pi)[:,None]*np.array([np.sin(t),np.cos(t)])
    z=np.zeros(len(x))
    o=np.ones(len(x))
    terms=[(o,z),(z,o)]
    if frame!='translation':terms.append((-N,E))
    if frame=='similarity':terms.append((E,N))
    if frame=='affine':terms.extend([(E,z),(z,N),(N,E)])
    B=np.array(terms).transpose(2,1,0)
    a=np.radians(angle)
    W=np.diag(1/np.array(axes))@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
    return signal@W.T,W@B

def norm(z):
    return np.max(np.linalg.norm(z,axis=1))

def solve(y,A,cap=None,directions=32):
    count,_,p=A.shape
    t=np.arange(2*directions)*np.pi/directions
    v=np.stack((np.cos(t),np.sin(t)),axis=1)
    M=(v@A).reshape(-1,p)
    b=(y@v.T).ravel()
    free=p if cap is None else 3
    limits=[(None,None)]*free+[(-cap,cap)]*(p-free) if cap is not None else [(None,None)]*p
    fit=linprog(np.r_[np.zeros(p),1.],A_ub=np.c_[M,-np.ones(len(b))],b_ub=b,
                bounds=limits+[(0,None)],method='highs',
                options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not fit.success:raise RuntimeError(fit.message)
    beta=fit.x[:-1]
    if cap is not None:beta[free:]=np.clip(beta[free:],-cap,cap)
    direct=norm(y-A@beta)
    assert direct<=fit.fun/np.cos(np.pi/(2*directions))+2e-8
    # Turn the projection dual into a block-norm lower bound.
    q=fit.ineqlin.marginals.reshape(count,-1)@v
    C=A.reshape(-1,p)[:,:free]
    q=q.ravel()
    q-=C@np.linalg.lstsq(C,q,rcond=None)[0]
    den=np.linalg.norm(q.reshape(-1,2),axis=1).sum()
    if den<1e-10:
        assert direct<2e-8
        return 0.,direct,fit.fun,beta
    q/=den
    sv=np.linalg.svd(C,compute_uv=False)
    assert sv[-1]>1e-10
    scale=2*np.sqrt(count)*norm(y)
    dual=q@y.ravel()
    if cap is not None:
        extra=A.reshape(-1,p)[:,free:]
        dual-=cap*np.abs(extra.T@q).sum()
        scale+=np.linalg.norm(extra)*np.sqrt(p-free)*cap
    dual-=np.linalg.norm(C.T@q)*scale/sv[-1]
    assert dual<=direct+1e-8 and dual>=fit.fun-1e-7
    return max(0,dual-1e-9),direct+1e-9,fit.fun,beta

def support(y,A,eps):
    n=len(y)
    for size in range(n,0,-1):
        for ids in combinations(range(n),size):
            k=list(ids)
            C=A[k].reshape(2*size,-1)
            z=y[k].ravel()
            beta=np.linalg.lstsq(C,z,rcond=1e-12)[0]
            if np.max(np.abs(z-C@beta))<=eps:return n-size
    return n
