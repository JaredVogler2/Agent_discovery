"""Aggregate candidate sets on tiles with a halo. Zero is background."""
import csv
from collections import Counter,defaultdict
from math import floor
import numpy as np
from scipy.ndimage import maximum_filter,minimum_filter


def emit(path,header,rows):
    with open(path+'.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)


def patterns(a,b,r,margin=0):
    valid=(a>0)&(b>0)
    core=valid.copy()
    if margin:
        assert margin>=r
        core[:margin]=core[-margin:]=False
        core[:,:margin]=core[:,-margin:]=False
    if not core.any(): return Counter()
    size=2*r+1
    def multi(x):
        lo=minimum_filter(np.where(x,x,2**30),size,mode='constant',cval=2**30)
        return maximum_filter(x,size,mode='constant',cval=0)>lo
    ambiguous=core&(multi(a)|multi(b)) if r else np.zeros_like(valid)
    interior=minimum_filter(valid,size,mode='constant',cval=0) if r else valid
    rows=Counter()
    for inside in (False,True):
        select=core&~ambiguous&(interior==inside)
        k,counts=np.unique((a[select].astype('int64')<<32)+b[select],return_counts=True)
        for z,n in zip(k.tolist(),counts.tolist()):
            u,v=z>>32,z%(1<<32)
            rows[u,v,(u,),(v,),inside]+=n
    for i,j in zip(*np.nonzero(ambiguous)):
        region=np.s_[max(i-r,0):i+r+1,max(j-r,0):j+r+1]
        def labels(x):
            return tuple(sorted(set(x[region].ravel().tolist())-{0}))
        rows[int(a[i,j]),int(b[i,j]),labels(a),labels(b),bool(interior[i,j])]+=1
    assert sum(rows.values())==core.sum()
    return rows


def compress(rows,f,g):
    out=defaultdict(lambda:[0,0])
    for (a,b,left,right,inside),n in rows.items():
        x=tuple(sorted({f[j] for j in left}))
        y=tuple(sorted({g[j] for j in right}))
        entry=out[f[a],g[b],x,y]
        entry[0]+=n
        if inside: entry[1]+=n
    string=lambda x:' '.join(map(str,x))
    return [[a,b,string(x),string(y),n,i] for (a,b,x,y),(n,i) in sorted(out.items())]


def tiles(shapes):
    table=defaultdict(list)
    for rid,p in enumerate(shapes[1:],1):
        if p.is_empty: continue
        x,y,u,v=p.bounds
        for a in range(floor((x-40)/4000),floor((u+40)/4000)+1):
            for b in range(floor((y-40)/4000),floor((v+40)/4000)+1):
                table[a,b].append((rid,p))
    return table


def layer(records,x,y):
    import shapely as sh
    grid=np.zeros((len(y),len(x)),dtype='int32')
    ties=np.zeros_like(grid,dtype=bool)
    for rid,p in records:
        l,d,h,u=p.bounds
        s=slice(x.searchsorted(l),x.searchsorted(h,side='right'))
        t=slice(y.searchsorted(d),y.searchsorted(u,side='right'))
        if s.start>=s.stop or t.start>=t.stop: continue
        hit=sh.intersects_xy(p,x[s],y[t,None])
        view=grid[t,s]
        ties[t,s]|=hit&(view>0)
        view[hit&(view==0)]=rid
    return grid,ties
