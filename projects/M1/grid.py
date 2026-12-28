"""Enumerate strictly blocked cuts using exact integer distances and bit sets."""
from itertools import combinations_with_replacement,product
from functools import reduce
from operator import or_
import numpy as np
import csv,gzip,io

def distance(n,edges,cap,S):
    # Units of 1/n. Arc i to j means h_j <= h_i+cost.
    d=np.full((n,n),10000,dtype=np.int32)
    np.fill_diagonal(d,0)
    for i,j in edges:
        for x,y in [(i,j),(j,i)]:
            d[x,y]=-1 if S>>y&1 and not S>>x&1 else n*cap
    for k in range(n):
        d=np.minimum(d,d[:,k,None]+d[None,k,:])
    assert np.all(np.diag(d)==0)
    return d

def compute(n,edges,cap,opts):
    boxes=np.array(list(product(range(len(opts)),repeat=n)),dtype=np.uint8)
    lo,hi=np.array(opts,dtype=np.int32)[boxes].transpose(2,0,1)
    cuts=range(1<<n)
    allcuts=(1<<(1<<n))-1
    dist=np.array([distance(n,edges,cap,s) for s in cuts])
    # For every endpoint pair and interval difference precompute allowed cuts.
    feasible=np.full(len(lo),allcuts,dtype=np.uint64)
    for x,y in product(range(n),repeat=2):
        mask=np.array([sum(1<<s for s in cuts if dist[s,x,y]>=k*n)
                       for k in range(-5,6)],dtype=np.uint64)
        feasible &= mask[lo[:,y]-hi[:,x]+5]
    L=(lo*n)[:,:,None]-dist[0]
    U=(hi*n)[:,:,None]+dist[0]
    L=L.max(axis=1)
    U=U.min(axis=1)
    assert np.array_equal((L<=U).all(axis=1),feasible!=0)
    forced=np.zeros((len(lo),n),dtype=np.uint8)
    for i,j in edges:
        for x,y in [(i,j),(j,i)]:
            forced[:,x] |= (L[:,x]>=U[:,y]).astype(np.uint8)<<y
    return lo,hi,feasible,forced,dist

def evaluate(n,source,feasible,forced):
    complete=(1<<n)-1
    containing=[sum(1<<s for s in range(1<<n) if s>>x&1) for x in range(n)]
    selected=feasible.copy()
    for x in range(n):
        if source>>x&1:selected &= np.uint64(containing[x])
    I=np.zeros(len(selected),dtype=np.uint8)
    for x in range(n):
        I|=((selected & ~np.uint64(containing[x]))==0).astype(np.uint8)<<x
    F=np.full(len(selected),source,dtype=np.uint8)
    for _ in range(n):
        F |= reduce(or_,(forced[:,x]*((F>>x)&1) for x in range(n)))
    assert np.all(F&I==F)
    has_min=((selected>>I.astype(np.uint64))&1).astype(bool)
    return F,I,has_min

def direct(box,edges,n,cap,actual,forced,examples):
    # Enumerate mesh vectors with direct traversal. No cut inequalities.
    reachable=set()
    intersection=[(1<<n)-1]*n
    masks=0
    for h in product(*(range(n*a,n*b+1) for a,b in box)):
        if any(abs(h[i]-h[j])>cap*n for i,j in edges):continue
        out=[0]*n
        for i,j in edges:
            if h[i]>=h[j]:out[i]|=1<<j
            if h[j]>=h[i]:out[j]|=1<<i
        for x in range(n):intersection[x]&=out[x]
        closure=[1<<i|out[i] for i in range(n)]
        for x in range(n):
            for y in range(n):
                if closure[y]>>x&1:closure[y]|=closure[x]
        reachable.add(tuple(closure))
        for s in range(1<<n):
            if all(not s>>i&1 or closure[i]&s==closure[i] for i in range(n)):
                masks|=1<<s
    assert masks==actual
    if not reachable:return
    assert list(forced)==intersection
    for s,(F,I,has_min) in examples.items():
        reached={reduce(or_,(c[x] for x in range(n) if s>>x&1)) for c in reachable}
        minimum=(1<<n)-1
        for r in reached:minimum&=r
        predicted=s
        for _ in range(n):
            for x in range(n):
                if predicted>>x&1:predicted|=intersection[x]
        assert (predicted,minimum,minimum in reached)==(F,I,has_min)

def witness(hi,dist,s,source,edges):
    n=len(hi)
    h=(hi[:,None]*n+dist[s]).min(axis=0)
    R=source
    for _ in range(n):
        for i,j in edges:
            for x,y in [(i,j),(j,i)]:
                if R>>x&1 and h[x]>=h[y]:R|=1<<y
    assert s&R==R
    return R,' '.join(map(str,h))

def run(rows,cols,cap,stats,cert):
    n=rows*cols
    edges=[(i,j) for i,j in combinations_with_replacement(range(n),2)
           if (j==i+1 and j%cols) or j==i+cols]
    opts=list(combinations_with_replacement(range(3),2)) if n==4 else [(i,i) for i in range(6)]+[(0,5),(1,3)]
    sources=list(range(1,16)) if n==4 else [1<<i for i in range(n)]
    if rows==2 and cols==3:sources.append(33)
    lo,hi,cuts,forced,dist=compute(n,edges,cap,opts)
    name=f'{rows}x{cols}c{cap}'
    ok=cuts!=0
    summary=[0]*3
    stored={}
    seen=set()
    with gzip.GzipFile(name+'.bin.gz','wb',mtime=0) as f:
        f.write(cuts.astype('<u8').tobytes())
        for s in sources:
            F,I,minimum=evaluate(n,s,cuts,forced)
            if n==4:stored[s]=(F,I,minimum)
            counts=[int(ok.sum()),int((ok&(F!=I)).sum()),int((ok&~minimum).sum())]
            summary=[x+y for x,y in zip(summary,counts)]
            stats.writerow([name,s,len(ok),*counts])
            for a in (F,I,minimum):f.write(np.where(ok,a,0).astype('u1').tobytes())
            for condition,kind in [(F!=I,'gap'),(~minimum,'no_min')]:
                key=kind,s.bit_count()
                if key in seen or not np.any(ok&condition):continue
                seen.add(key)
                i=int(np.flatnonzero(ok&condition)[0])
                print(name,kind,s,i,lo[i],hi[i],F[i],I[i],flush=True)
                for S in range(1<<n):
                    if S&s==s and int(cuts[i])>>S&1:
                        R,h=witness(hi[i],dist,S,s,edges)
                        cert.writerow([name,kind,s,i,F[i],I[i],S,R,h])
    if n==4:
        for i in range(len(ok)):
            direct(list(zip(map(int,lo[i]),map(int,hi[i]))),edges,n,cap,int(cuts[i]),forced[i],
                   {s:tuple(z[i] for z in a) for s,a in stored.items()})
    print(name,'boxes',len(ok),'feasible',int(ok.sum()),'queries/gaps/no_min',summary,flush=True)

if __name__=='__main__':
    with open('grid.csv','w') as f,open('witness.csv','w') as g:
        a=csv.writer(f,lineterminator='\n')
        b=csv.writer(g,lineterminator='\n')
        a.writerow('graph source boxes feasible gap no_min'.split())
        b.writerow('graph kind source index F I cut reached height_ticks'.split())
        for params in [(2,2,1),(2,3,2),(2,3,5),(1,6,2)]:run(*params,a,b)
