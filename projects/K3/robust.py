"""Refit a free plane after deletion and certify exact radii."""
from fractions import Fraction as Q
from itertools import combinations,product
import csv,sys
import numpy as np
from scores import H,candidates,names,sites

def positions():
    with open('dev_sources.csv') as f:
        pos={r['site']:[round(1000*float(r[k])) for k in ('lon','lat')] for r in csv.DictReader(f)}
    xy=np.array([pos[s] for s in sites],int)
    for i,j,k in combinations(xy.tolist(),3):
        assert (j[0]-i[0])*(k[1]-i[1])!=(k[0]-i[0])*(j[1]-i[1])
    return xy

X=(H@positions()).astype(int)
code=(candidates@H.T).astype(int)
pairs=list(combinations(range(25),2))
diff=np.array([code[i]-code[j] for i,j in pairs])

def masks(k):
    for drop in combinations(range(15),k):
        keep=np.ones(15,bool)
        keep[list(drop)]=False
        yield drop,keep

def radius(k,plane,verbose=True):
    best=None
    for drop,keep in masks(2*k):
        z=diff[:,keep]
        norm=(z*z).sum(axis=1).tolist()
        if plane:
            x=X[keep]
            (a,b),(_,c)=(x.T@x).tolist()
            det=a*c-b*b
            assert det>0
            nums=[n*det-c*i*i+2*b*i*j-a*j*j for n,(i,j) in zip(norm,(z@x).tolist())]
        else:
            nums=norm
            det=1
        v=min(nums)
        val=Q(v,det)
        assert val>0
        if best is None or val<best:
            best=val
            i,j=pairs[nums.index(v)]
            how=(drop,names[i],names[j])
    if verbose:
        print('plane' if plane else 'raw',k,'radius squared',best/4,'radius',format(float(best/4)**.5,'.10f'),'example',how)
    return float(best/4)**.5

def matrices(k,plane):
    mats=[]
    for _,keep in masks(k):
        P=np.diag(keep.astype(float))
        if plane:
            x=P@X
            P-=x@np.linalg.pinv(x)
        mats.append(P)
    return np.hstack(mats)

def solve(Y,proj):
    for t in range(0,len(Y),48):
        x=Y[t:t+48]
        r=(x[:,None,:]-code).reshape(-1,15)
        transformed=(r@proj).reshape(len(x),25,-1,15)
        losses=np.einsum('ijkl,ijkl->ijk',transformed,transformed).min(axis=2)
        choices=np.argmin(np.round(losses,10),axis=1)
        for i,c in enumerate(choices): yield c,np.sqrt(losses[i,c])

def stress(k):
    y=[]
    truth=[]
    for g in ((0,0),(.08,0),(0,.18)):
        for drop,keep in masks(k):
            for val in product((-20,20),repeat=k):
                e=X@np.array(g)/1000
                e[list(drop)]+=val
                y.extend(code+e)
                truth.extend(range(25))
    for (j,error),i in zip(solve(np.array(y),matrices(k,True)),truth,strict=True):
        assert j==i and error<1e-8
    print('synthetic',k,len(y),'correct')

if __name__=='__main__':
    for k in range(3):
        for plane in (False,True): radius(k,plane)
        if k: stress(k)
