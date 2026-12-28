"""Pair estimators and candidate-space projections."""
from functools import lru_cache
from itertools import combinations
import numpy as np
from design import sites

core=np.arange(12,348)
pairs=list(combinations(range(6),2))
H=np.array([np.eye(6)[j]-np.eye(6)[i] for i,j in pairs])
candidates=np.vstack([np.zeros(6),*[d*v for v in np.eye(6) for d in (-2,-1,1,2)]])
names=['none']+[site+str(d) for site in sites for d in (-2,-1,1,2)]

def center(a):
    return a-a.mean(axis=0)

def features(a):
    return center(np.hstack([a[core+i] for i in (-1,0,1)]))

def train(blocks):
    fits={}
    for i,j in pairs:
        lhs=np.vstack([features(b[i]) for b in blocks])
        rhs=np.vstack([center(b[j,core]) for b in blocks])
        fits[i,j]=np.linalg.lstsq(lhs,rhs,rcond=None)[0]
    return fits

def projectors(pos):
    X=H@pos
    assert np.linalg.matrix_rank(X)==2
    return {'Raw':np.eye(15),'Plane':np.eye(15)-X@np.linalg.pinv(X)}

def radius(P):
    code=candidates@H.T@P.T
    squares=[np.sum((a-b)**2) for a,b in combinations(code,2)]
    assert min(squares)>0
    return np.sqrt(min(squares))/2

def solve(y,P):
    residual=(y[:,None,:]-candidates@H.T)@P.T
    sq=np.sum(residual**2,axis=2)
    labels=np.argmin(np.round(sq,10),axis=1)
    return labels,np.sqrt(sq[np.arange(len(labels)),labels])

def norm(a):
    return a/np.linalg.norm(a)

def score(block,fits,pos,perturb):
    data=block.copy()
    delays=np.zeros(6)
    if perturb=='mix':
        data[3]=data[3]@np.array([[0,.5,1],[-2,0,0],[0,0,1]])
    elif perturb=='filter':
        data[3,2:,2]=.25*data[3,2:,2]+.75*data[3,1:-1,2]
    elif perturb=='lon': delays=.08*center(pos[:,0])
    elif perturb=='lat': delays=.18*center(pos[:,1])
    else: assert perturb=='base'

    @lru_cache(None)
    def extract(i,offset):
        t=core+offset-delays[i]
        j=np.floor(t).astype(int)
        assert min(j)>0 and max(j)+1<360
        frac=(t-j)[:,None]
        return center(data[i,j]*(1-frac)+data[i,j+1]*frac)

    @lru_cache(None)
    def matrices(i,offset):
        a=extract(i,offset)
        assert np.linalg.matrix_rank(a)==3
        return norm(a),np.linalg.qr(a,mode='reduced')[0]

    @lru_cache(None)
    def estimate(i,j,di,dj):
        a,q=matrices(i,-di)
        pred=norm(np.hstack([extract(i,h-di) for h in (-1,0,1)])@fits[i,j])
        lags=sorted(range(-5,6),key=lambda v:(abs(v),v))
        scores=[]
        for lag in lags:
            b,r=matrices(j,lag-dj)
            scores.append([np.sum(a*b),np.sum(pred*b),np.sum((q.T@r)**2)/3])
        assert np.all(np.isfinite(scores))
        return np.array(lags)[np.argmax(np.round(scores,10),axis=0)]
    y=np.array([[estimate(i,j,int(c[i]),int(c[j])) for i,j in pairs] for c in candidates])
    return dict(zip('VFS',y.transpose(2,0,1)))
