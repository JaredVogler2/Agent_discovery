"""Independent host residual using scalar determinant contrasts."""
import numpy as np
import json
meta=json.load(open('geometry.json'))
series=np.load('responses.npz')
def project(a):
    # Input trailing dimensions are number of rows, [minus,plus,dx,dy].
    B=a[...,2:]
    gram=B.swapaxes(-1,-2)@B
    coef=np.linalg.solve(gram,B.swapaxes(-1,-2)@a[...,:2])
    return a[...,:2]-B@coef
def residual(pairs):
    x,y=np.moveaxis(np.concatenate(pairs,axis=-2),-1,0)
    c=(x*y).sum(-1)/(x*x).sum(-1)
    return np.linalg.norm(y-x*c[...,None],axis=-1)/len(pairs)**.5
for first in [0,4]:
    for f in [.2,.5]:
        full=[]
        summary=[]
        known=[]
        for j in range(first,first+4):
            xy=np.array(meta[j]['xy'])
            q=np.linalg.qr(np.column_stack([np.ones(len(xy)),xy]))[0]
            d=series['q'+str(j)]
            a=np.concatenate([d[...,0].swapaxes(-1,-2),
                              (1-f)*d[...,0,:,1:]+f*d[...,1,:,1:]],axis=-1)
            full.append(project(a))
            z=q.T@a
            known.append(z[...,:2])
            n=np.cross(z[...,2],z[...,3])
            n=n/np.linalg.norm(n,axis=-1,keepdims=True)
            summary.append(n[...,None,:]@z[...,:2])

        m,p,k=map(residual,(summary,full,known))
        print(first,f)
        for result in (m,k):
            print(np.round(np.median(np.log2(result[0,1:3]/result[0,:2]),axis=1),5))
        for h in (1,2):
            r=m[h,4]
            print(h,np.sum((r>1e-7)&(10*r<k[h,4])),round(float(np.median(p[h,4]/r)),5))
