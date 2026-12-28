"""Bracket the continuous shared cost numerically, then submit endpoints to verify.py."""
import csv
import numpy as np
from functools import lru_cache


@lru_cache(None)
def indices(n):
    x,y=np.indices((n+1,n+1))
    lo=-np.minimum(x,y)
    hi=n-np.maximum(x,y)
    # Changes to half-sum and half-difference in units t/n.
    return np.array([[y-x+p,y-x-p] for p in (lo,hi)])+n


def solver(A,B,s,d,n):
    idx=indices(n)[(s*d<0).astype(int)]
    phase=np.radians(np.stack([(A+B)/2,(A-B)/2],axis=1))
    pos=phase[:,0 if d==1 else 1]
    unit=np.linspace(-1.,1.,2*n+1)
    fixed=np.arange(4)[:,None,None]
    def score(t):
        t=np.radians(t)
        worst=pos+s*t
        M=np.where(s>0,np.cos(worst),np.sin(worst))**-2
        bound=M.sum()*(2*t/n)**2/8
        angle=phase[:,:,None]+unit*t
        v=np.log(np.where(s[:,None,None]>0,np.cos(angle),np.sin(angle)))
        W=d*(v[fixed,0,idx[:,0]]-v[fixed,1,idx[:,1]])
        # Max-plus paths of two steps, close cycle by matching reversed endpoints.
        part=(W[0,:,:,None]+W[1,None,:,:]).max(1)
        other=(W[2,:,:,None]+W[3,None,:,:]).max(1)
        H=np.max(part+other.T)
        return H,H+bound
    return score


def bracket(fun,ind):
    def bisect(which):
        lo,hi=0.,2*ind
        for _ in range(21):
            t=(lo+hi)/2
            if fun(t)[which]<0:
                lo=t
            else:
                hi=t
        return lo,hi
    return max(ind,bisect(1)[0])-ind*1e-7,bisect(0)[1]+ind*1e-7


def records():
    with open('cases.csv') as src,open('results.csv') as res:
        for r,v in zip(csv.DictReader(src),csv.DictReader(res),strict=True):
            assert r['id']==v['id']
            if v['status']=='tested':
                yield r,v


def main():
    widths={8:[],32:[]}
    with open('proposals.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['id','direction','ind','lo8','hi8','lo32','hi32'])
        for r,v in records():
            a,b=[np.array([float(r[p+str(i)]) for i in range(1,5)]) for p in ['alpha','beta']]
            s=np.array([1 if x=='C' else -1 for x in r['mode']])
            d=1 if float(v['nominal'])<0 else -1
            ind=float(v['ind'])
            pairs=[]
            for n in widths:
                fun=solver(a,b,s,d,n)
                lo,hi=bracket(fun,ind)
                assert fun(lo)[1]<0 and fun(hi)[0]>0
                if r['family']=='sharp':
                    assert lo<=float(r['epsilon'])<=hi
                if r['family']=='lower':
                    assert lo<=float(v['explicit'])
                if r['family']=='mixed':
                    widths[n].append((hi-lo)/ind)
                pairs.extend([lo,hi])
            l,h,L,H=pairs
            assert l<=H and L<=h
            writer.writerow([r['id'],d,ind,*[f'{x:.13f}' for x in pairs]])
    for n,vals in widths.items():
        print('intervals',n,'mixed widths normalized',np.percentile(vals,[0,50,95,100]))


if __name__=='__main__':
    main()
