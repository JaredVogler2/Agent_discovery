"""GNSS independent affine contrasts and rotation-dependent enclosing circles."""
import csv
import numpy as np
from itertools import combinations
from scipy.optimize import minimize_scalar

theta=np.deg2rad(320)
p=np.array([np.sin(theta),np.cos(theta)])
scale=np.array([2.,3.])
with open('design.csv') as f: rows=list(csv.DictReader(f))
triples=np.array(list(combinations(range(6),3))).T
def radius(a):
    x,y,z=a[triples]
    u,v=y-x,z-x
    d=np.stack([np.sum(w*w,axis=1) for w in (u,v,v-u)])
    acute=d.sum(0)>2*d.max(0)
    best=d.max()/4
    if acute.any():
        det=u[:,0]*v[:,1]-u[:,1]*v[:,0]
        best=max(best,np.max(d[:,acute].prod(0)/(4*det[acute]**2)))
    return np.sqrt(best)

def residual(coords):
    x=coords@np.array([p[1],-p[0]])
    signal=(np.arctan(x/2)-np.arctan(x/12))/np.pi
    s=signal[:,None]*p/scale
    turn=coords[:,::-1]*np.array([-1,1])/scale
    lim=2*radius(s)/radius(turn)
    sol=minimize_scalar(lambda t:radius(s-t*turn),bounds=(-lim,lim),
                        method='bounded',options={'xatol':1e-15})
    assert sol.success
    X=np.c_[np.ones(6),coords]
    error=0.
    for sub in combinations(range(6),4):
        mat=X[list(sub)]
        assert np.linalg.matrix_rank(mat)==3
        weights=np.linalg.svd(mat.T)[2][-1]
        error=max(error,abs(weights@signal[list(sub)])/abs(weights).sum())
    return sol.fun,error*np.linalg.norm(p/scale)

for label in ('peak','spread','near'):
    coords=np.array([[float(r[k]) for k in ['E','N']] for r in rows if int(r[label])])
    assert coords.shape==(8,2)
    vals=[residual(coords[list(sub)]) for sub in combinations(range(8),6)]
    print(label,*(f'{v:.7f}' for v in 2/np.min(vals,axis=0)))
