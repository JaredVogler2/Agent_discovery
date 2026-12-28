"""Independent three-dimensional edge enumeration without scale elimination."""
import numpy as np
from itertools import combinations
import csv

def storm(m):
    totals=m.sum(0)
    kinetic=totals*np.array([2,8,32])
    w=np.array([m[j:j+6].sum(0) for j in range(len(m)-5)])
    # Remove windows strictly dominated on the full box.
    dif=w[:,None,:]-w[None,:,:]
    w=w[~((dif+np.maximum(dif,0)).sum(2)<-1.e-10).any(1)]
    return totals,kinetic,w

def peak_ratio(a,b,G,h):
    _,ea,wa=a
    _,eb,wb=b
    best=0.
    for d in wb:
        rows=np.vstack([G,[v-d for v in wb if np.any(v!=d)] or [np.zeros(3)]])
        rhs=np.pad(h,(0,len(rows)-len(G)))
        # Every intersection line of two supporting planes, clipped by all.
        i,j=np.array(list(combinations(range(len(rows)),2))).T
        n=np.cross(rows[i],rows[j])
        keep=np.linalg.norm(n,axis=1)>1.e-11
        i,j,n=i[keep],j[keep],n[keep]
        n/=np.linalg.norm(n,axis=1)[:,None]
        p=np.linalg.solve(np.stack([rows[i],rows[j],n],1),
             np.stack([rhs[i],rhs[j],np.zeros(len(i))],1)[...,None])[...,0]
        gap=rhs-p@rows.T
        rate=n@rows.T
        with np.errstate(divide='ignore',invalid='ignore'):
            low=np.where(rate<-1.e-11,gap/rate,-np.inf).max(1)
            high=np.where(rate>1.e-11,gap/rate,np.inf).min(1)
        valid=(low<=high+1.e-10)&((np.abs(rate)>1.e-11)|(gap>=-1.e-10)).all(1)
        start=p[valid]+n[valid]*low[valid,None]
        step=n[valid]*(high-low)[valid,None]
        if not len(start): continue
        def quad(e,w):
            u=(start@e)[:,None]
            v=(step@e)[:,None]
            r=start@w.T
            s=step@w.T
            return u*r,u*s+v*r,v*s
        A,B,C=quad(ea,wa)
        D,E,F=quad(eb,d[None,:])
        g,k,l=B*D-A*E,2*(C*D-A*F),C*E-B*F
        # derivative g+k*t+l*t^2, stable quadratic formula
        z=-.5*(k+np.copysign(np.sqrt(np.maximum(0,k*k-4*l*g)),k))
        with np.errstate(divide='ignore',invalid='ignore'):
            for t in [0,1,np.clip(z/l,0,1),np.clip(g/z,0,1)]:
                score=(A+t*(B+t*C))/(D+t*(E+t*F))
                best=max(best,np.nan_to_num(score).max())
    return best

if __name__=='__main__':
    data=np.load('inputs.npz')
    with open('independent.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['index','lower','upper'])
        for idx,(m,y) in enumerate(zip(data['stable'],data['gauge'])):
            a,b=map(storm,m)
            T=np.stack([a[0],b[0]])
            G=np.vstack([np.eye(3),-np.eye(3),T,-T])
            h=np.r_[[2]*3,[-1]*3,y*1.05,-y*.95]
            lo=1/peak_ratio(b,a,G,h)
            hi=peak_ratio(a,b,G,h)
            assert lo<=hi+1.e-8
            out.writerow([idx,f'{lo:.11g}',f'{hi:.11g}'])
