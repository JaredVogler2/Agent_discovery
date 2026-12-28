"""Registered follow-up on all connected labeled graphs through five vertices."""
import csv
from itertools import combinations,product
from collections import Counter,defaultdict
from grid import compute,evaluate,distance
import numpy as np

def reach(edges,h,source):
    arc=[0]*len(h)
    for i,j in edges:
        assert abs(h[i]-h[j])<=2
        if h[i]>=h[j]:arc[i]|=1<<j
        if h[j]>=h[i]:arc[j]|=1<<i
    return follow(arc,source),arc

def follow(arc,source):
    r=source
    for _ in arc:
        for x,a in enumerate(arc):
            if r>>x&1:r|=a
    return r

def allgraphs():
    opts=[(1,1),(3,3),(0,4)]
    summary=defaultdict(Counter)
    with open('diameter.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('n graph diameter boxes queries boundary gap no_min singleton_gap singleton_no_min'.split())
        for n in range(1,6):
            universe=list(combinations(range(n),2))
            for mask in range(1<<len(universe)):
                edges=[e for k,e in enumerate(universe) if mask>>k&1]
                d=distance(n,edges,1,0)//n
                diam=int(d.max())
                if diam>=n:continue
                lo,hi,cuts,forced,_=compute(n,edges,2,opts)
                assert np.all(cuts)
                count=Counter(graphs=1,boxes=len(cuts))
                for s in range(1,1<<n):
                    F,I,yes=evaluate(n,s,cuts,forced)
                    blocked=(cuts>>np.uint64(s))&1
                    assert not np.any((F!=s)&(blocked==1))
                    gap=int((I!=F).sum())
                    fails=int((~yes).sum())
                    count.update(queries=len(cuts),boundary=int(((F==s)&(blocked==0)).sum()),
                                 gap=gap,no_min=fails)
                    if s.bit_count()==1:
                        count.update(singleton_gap=gap,singleton_no_min=fails)
                assert bool(count['boundary'])==bool(count['no_min'])==(diam>=3)
                if diam>=3:
                    a,z=map(int,np.argwhere(d==3)[0])
                    levels=d[a]
                    source=sum(1<<v for v,t in enumerate(levels) if t in (0,2))
                    high=[3,4,2]+[1]*n
                    low=[3,2,0]+[1]*n
                    r,_=reach(edges,[high[t] for t in levels],source)
                    q,_=reach(edges,[low[t] for t in levels],source)
                    assert (r&q)==source
                    assert q>>z&1==0
                    box=sum((1 if i==a else 0 if i==z else 2)*3**(n-i-1) for i in range(n))
                    assert (int(cuts[box])>>source)&1==0
                summary[n,diam].update(count)
                w.writerow([n,mask,diam,*[count[k] for k in 'boxes queries boundary gap no_min singleton_gap singleton_no_min'.split()]])
    for key,row in sorted(summary.items()):
        print(*key,dict(row),flush=True)

def rectangles():
    for n in (6,9):
        edges=[(i,j) for i,j in combinations(range(n),2) if j==i+3 or j==i+1 and j%3!=0]
        possible=set()
        F=[(1<<n)-1]*n
        I=(1<<n)-1
        count=0
        from fractions import Fraction as Q
        for x,y in product(range(3*n,5*n+1),range(n,3*n+1)):
            if abs(x-y)>2*n:continue
            h=[4,3,1,Q(x,n),Q(y,n),2,3,2,2][:n]
            r,forced=reach(edges,h,1)
            I&=r
            F=[a&b for a,b in zip(F,forced)]
            possible.add(r)
            count+=1
        print('rectangle',n,'mesh surfaces',count,'R',sorted(possible),'I',I,'F',follow(F,1),'minimum',I in possible)
if __name__=='__main__':
    rectangles()
    allgraphs()
