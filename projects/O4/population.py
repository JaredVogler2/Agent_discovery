"""Population RMS from exact subset counts and double precision matrix sums."""
from functools import cache
from math import comb,sqrt
from itertools import product,combinations
import csv
import numpy as np
from collections import defaultdict

@cache
def moments(n,p,q,z):
    # Four class capacities. Only samples reaching both quorums contribute.
    both,left,right,neither=z,p-z,q-z,n-p-q+z
    ans=[]
    for m in (11,12):
        bb=ss=bs=sb=0
        for a in range(max(18-m,m-neither-left-right),min(both,m)+1):
            for b in range(max(0,9-a),min(m-9,left)+1):
                for c in range(max(0,9-a),min(m-9,right,m-a-b)+1):
                    d=m-a-b-c
                    if d>neither:continue
                    w=comb(both,a)*comb(left,b)*comb(right,c)*comb(neither,d)
                    h=1 if a+b==9 else 4
                    k=1 if a+c==9 else 4
                    bb+=w
                    bs+=w*k
                    sb+=w*h
                    ss+=w*h*k
        den=comb(n,m)
        if m==11:ans.append(bb/den)
        else:ans.extend([bb/den,ss/(16*den),bs/(4*den),sb/(4*den)])
    return ans

def stats(sites):
    n=len(sites)
    t=sites[0].shape[1]
    I=np.eye(t)-1/t
    means=[]
    covs=[]
    for X in sites:
        c=X.sum(0).tolist()
        z=(X.T@X).tolist()
        raw=np.array([[moments(len(X),p,q,z[i][j]) for j,q in enumerate(c)]
                      for i,p in enumerate(c)]).transpose(2,0,1)
        mu=np.stack([np.diag(raw[0]),np.diag(raw[1]),np.diag(raw[3])])
        assert np.allclose(mu[0],mu[2],atol=1e-14,rtol=0)
        means.append(mu@I)
        covs.append(I@(raw[:4]-mu[[0,1,2,1],:,None]*mu[[0,1,2,2],None,:])@I)
    scale=comb(n,2)*t
    means=np.array(means)
    c=np.array(covs)
    rest=means.sum(0)-means
    avg=(means*rest).sum((0,2))/(2*scale)
    first=np.einsum('nki,nkij,nkj->k',rest[:,[0,1,2,1]],c,rest[:,[0,1,2,2]])
    second=(c*(c.sum(0)-c)).sum((0,2,3))/2
    va,vb,vs,bs=(first+second)/scale**2
    r=va-vs
    d=r+vb+vs-2*bs+(avg[1]-avg[2])**2
    assert min(va,vb,vs,r,d,vb+vs-2*bs)>=-1e-12
    return sqrt(max(0,r)),sqrt(max(0,d)),sqrt(max(0,r)/d)

def check():
    sites=[np.zeros((12,4),dtype=int) for _ in range(3)]
    # Construct exact year counts including ties.
    for r,x in enumerate(sites):
        for j,k in enumerate([(9,10,5,9),(11,9,8,9),(9,5,10,8)][r]):
            x[:,j]=(np.arange(12)+j+r)%12<k
    def network(rows):
        x=np.array(rows,dtype=float)
        x-=x.mean(1,keepdims=True)
        return sum(i@j for i,j in combinations(x,2))/12
    B=network([x.sum(0)>=9 for x in sites])
    A=[network([x.sum(0)-x[i]>=9 for x,i in zip(sites,omits)]) for omits in product(range(12),repeat=3)]
    a=np.std(A)
    b=np.sqrt(np.mean((np.array(A)-B)**2))
    assert np.allclose(stats(sites),[a,b,a/b],atol=1e-12,rtol=0)
    print('toy',len(A),a,b,a/b)

if __name__=='__main__':
    check()
    for state in ['co','ut']:
        data=defaultdict(list)
        for code,name,*series in list(csv.reader(open(state+'-raw.csv')))[1:]:
            x=list(map(int,series))
            data[code].append([int(20*x[i]<=3*sum(x[i-4:i])) for i in range(4,len(x))])
        print(state,*stats([np.array(x) for x in data.values()]))

