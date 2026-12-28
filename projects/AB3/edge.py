"""Sharp modeled EI30 extrema for three classes with strictly positive totals."""
import numpy as np

def event(depth, energy=None):
    t = depth.sum(axis=0)
    e = t*np.array([2,8,32]) if energy is None else np.asarray(energy)
    w = np.lib.stride_tricks.sliding_window_view(depth,6,axis=0).sum(axis=2)*2
    return t,e,w[w.sum(axis=1)>0]

def score(s,x):
    return (s[1] @ x)*(s[2] @ x).max(axis=0)

def clip(p,lines):
    # Rows are vertices, all line values must be nonnegative
    if not len(p):
        return p
    values = p @ lines.T
    if (values.max(axis=0) < -1e-12).any():
        return p[:0]
    for line in lines[values.min(axis=0)<-1e-12]:
        v = p @ line
        v[np.abs(v)<1e-12] = 0
        if (v<0).all():
            return p[:0]
        if (v>=0).all():
            continue
        out=[]
        for i,r in enumerate(p):
            if v[i]*v[i-1] < 0:
                out.append(p[i-1] + (r-p[i-1])*(v[i-1]/(v[i-1]-v[i])))
            if v[i]>=0:
                out.append(r)
        p=np.asarray(out)
    return p

def polygon(s,gauge,width):
    # Rays z=(x0/x2,x1/x2,1), projective coordinates
    p=np.array([[.5,.5,1],[2,.5,1],[2,2,1],[.5,2,1]])
    if width is None:
        return clip(p,np.array([[2,-1,0],[-1,2,0]]))
    a = np.vstack((np.eye(3),*[r[0]/g for r,g in zip(s,gauge)]))
    lo=np.r_[np.ones(3),np.full(len(s),1-width)]
    hi=np.r_[np.full(3,2.),np.full(len(s),1+width)]
    return clip(p,(hi[None,:,None]*a[:,None,:] - lo[:,None,None]*a[None,:,:]).reshape(-1,3))

def cells(p,w):
    values=p @ w.T
    # discard windows strictly dominated over the polygon
    i=values.mean(axis=0).argmax()
    w=w[(values-values[:,i,None]).max(axis=0)>=-1e-12]
    for a in w:
        q=clip(p,a-w)
        if len(q):
            yield q,a

def min_ratio(p,A,B):
    # minimize S_A/S_B. Rows parameterize active-cell edges,
    # columns enumerate B windows without clipping.
    pts=[]; dirs=[]; peaks=[]
    for q,a in cells(p,A[2]):
        pts.append(q)
        dirs.append(np.roll(q,-1,axis=0)-q)
        peaks.extend([a]*len(q))
    p=np.vstack(pts); v=np.vstack(dirs); a=np.array(peaks)
    def poly(e,w,paired):
        b=(p@e)[:,None]; h=(v@e)[:,None]
        f=lambda x: (x*w).sum(axis=1,keepdims=True) if paired else x@w.T
        r=f(p); d=f(v)
        return b*r,h*r+b*d,h*d
    n0,n1,n2=poly(A[1],a,True)
    d0,d1,d2=poly(B[1],B[2],False)
    # coefficients of derivative numerator
    c=n1*d0-n0*d1
    b=2*(n2*d0-n0*d2)
    a=n2*d1-n1*d2
    best=(n0/d0).min()
    disc=b*b-4*a*c
    i,j=np.where(disc>=0)
    if len(i):
        u=-.5*(b[i,j]+np.copysign(np.sqrt(disc[i,j]),b[i,j]))
        with np.errstate(divide='ignore',invalid='ignore'):
            for z in (u/a[i,j],c[i,j]/u):
                ok=(z>0)&(z<1)
                if ok.any():
                    x=p[i[ok]]+z[ok,None]*v[i[ok]]
                    best=min(best,(score(A,x.T)/score(B,x.T)).min())
    return best

def shared(s,gauge,width):
    p=polygon(s,gauge,width)
    if not len(p):
        return np.nan,np.nan
    return min_ratio(p,*s),1/min_ratio(p,*s[::-1])

def fixed_total(s,target,lower):
    t,e,w=s
    j=t.argmax()
    p=np.array([[1.,1.,1.],[2.,1.,1.],[2.,2.,1.],[1.,2.,1.]])
    p[:,[2,j]]=p[:,[j,2]]
    p[:,j]+=(target-p@t)/t[j]
    a=np.eye(3)[j]
    p=clip(p,np.array([a-t/target,2*t/target-a]))
    if lower:
        return min(score(s,q.T).min() for q,_ in cells(p,w))
    # Maximum of each individual product. Check each original edge.
    best=score(s,p.T).max()
    v=np.roll(p,-1,axis=0)-p
    c=(v@e)[:,None]*(v@w.T)
    b=(v@e)[:,None]*(p@w.T)+(p@e)[:,None]*(v@w.T)
    mask=(c<0)&(b>0)&(b+2*c<0)
    if mask.any():
        i,j=np.where(mask)
        x=p[i]-(b[i,j]/(2*c[i,j]))[:,None]*v[i]
        best=max(best,score(s,x.T).max())
    return best

def independent(s,gauge,width):
    ranges=[]
    for r,g in zip(s,gauge):
        m=r[0].sum()
        if width is None:
            v=score(r,np.ones(3))
            ranges.append((v,4*v))
        elif m>(1+width)*g or 2*m<(1-width)*g:
            return np.nan,np.nan
        else:
            ranges.append((fixed_total(r,max(m,(1-width)*g),True),
                           fixed_total(r,min(2*m,(1+width)*g),False)))
    (a,b),(c,d)=ranges
    return a/d,b/c
