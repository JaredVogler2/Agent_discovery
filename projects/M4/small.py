"""Exhaustive arbitrary-partition cross-check against boundary assignments."""
import csv
from functools import lru_cache
from itertools import combinations,product

@lru_cache(None)
def partitions(n):
    if n==1:return ((0,),)
    return tuple(p+(c,) for p in partitions(n-1) for c in range(max(p)+2))

def compatible(X,Y,p,t,d):
    # Bits 0 and 1 mean large negative and large positive. Bits 2 and 3
    # denote values nonnegative and nonpositive, including small gaps.
    seen={}
    for x,a in zip(X,p):
        for y,b in zip(Y,t):
            val=(x<=y-d)+2*(x>=y+d)+4*(x>=y)+8*(x<=y)
            seen[a,b]=seen.get((a,b),0)|val
    promise=all(v&3!=3 for v in seen.values())
    certificate=all(v&5!=5 and v&10!=10 for v in seen.values())
    return promise,certificate

pairs=list(combinations(range(4),2))
def solve(graph,domain,allowed):
    # Domains are bit masks of candidate partitions; solve by forward checking.
    vertices=[sum((1<<(a+b-i)) for e,(a,b) in enumerate(pairs)
                  if graph>>e&1 and i in (a,b)) for i in range(4)]
    def search(left,domains):
        if not left:return True
        i=min(left,key=lambda j:(domains[j].bit_count(),-vertices[j].bit_count()))
        others=left-{i}
        options=domains[i]
        while options:
            bit=options&-options
            options-=bit
            adj=allowed[bit.bit_length()-1]
            fresh=domains.copy()
            for j in others:
                if vertices[i]>>j&1:fresh[j]&=adj
            if all(fresh[j] for j in others) and search(others,fresh):return True
        return False
    return bool(domain) and search(set(range(4)),[domain]*4)

def decision(B,q):
    if q>=B:return 1,[1]
    skips=[a for a in range(1<<(B-1)) if a.bit_count()==B-q and not a&(a<<1)]
    adj=[sum(1<<j for j,b in enumerate(skips) if not a&b) for a in skips]
    return (1<<len(skips))-1,adj

def same(w):
    cases=0
    for n in range(1,7):
        options=partitions(n)
        X=range(n)
        ordered=sum(1<<i for i,p in enumerate(options) if tuple(sorted(p))==p)
        for d in range(1,n+1):
            B=(n+d-1)//d
            adj=[[0]*len(options) for _ in range(2)]
            for i,p in enumerate(options):
                for j,t in enumerate(options):
                    for k,ok in enumerate(compatible(X,X,p,t,d)):
                        adj[k][i]|=int(ok)<<j
            for q in range(1,n+1):
                domain=sum(1<<i for i,p in enumerate(options) if max(p)<q)
                dom,allow=decision(B,q)
                for g in range(64):
                    yes=[solve(g,domain,a) for a in adj]
                    narrow=[solve(g,domain&ordered,a) for a in adj]
                    predicted=[g==0 or solve(g,dom,allow),g==0 or q>=B]
                    assert yes==narrow==predicted,(g,n,d,q)
                    if g==63:assert yes[0]==(q>=B-(B-1)//4)
                    if g==41:assert yes[0]==(q>=B-(B-1)//2)
                    w.writerow([n,d,g,q,*map(int,yes)])
                    cases+=1
    print('equal domain checks',cases)

def unequal(w):
    intervals=[range(i,j+1) for i in range(5) for j in range(i,5)]
    checks=0
    for X,Y,d in product(intervals,intervals,range(1,6)):
        best=[6,6]
        narrow=[6,6]
        for p,t in product(partitions(len(X)),partitions(len(Y))):
            q=max(max(p),max(t))+1
            for k,valid in enumerate(compatible(X,Y,p,t,d)):
                if valid:
                    best[k]=min(best[k],q)
                    if tuple(sorted(p))==p and tuple(sorted(t))==t:
                        narrow[k]=min(narrow[k],q)
        assert best==narrow
        w.writerow([X.start,X.stop-1,Y.start,Y.stop-1,d,*best])
        checks+=1
    print('unequal domain checks',checks)

if __name__=='__main__':
    for name,headers,method in [('same','N d graph q promise certificate',same),
                               ('unequal','lo1 hi1 lo2 hi2 d q_promise q_certificate',unequal)]:
        with open(name+'.csv','w') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(headers.split())
            method(w)
