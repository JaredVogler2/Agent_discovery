"""Enumerate all observed tables and all extreme allocation odds."""
from itertools import product
from collections import Counter,defaultdict
from terminal import tail,score,F

points=list(range(8))
for span in [0,1,2]:
    windows=[(i,i+span) for i in points]
    group=defaultdict(Counter)
    for pattern in product(range(4),repeat=8):
        A=[j for j,v in enumerate(pattern) if v&1]
        B=[j for j,v in enumerate(pattern) if v&2]
        T=sum(j>max(A)+span for j in B) if A else 0
        n,b,k,m=score(windows,pattern)
        assert T==k
        if not 0<b<n:continue
        d=tuple(j for j,v in enumerate(pattern) if v in (1,2))
        shared=tuple(j for j,v in enumerate(pattern) if v==3)
        group[d,shared,b][T]+=1
    evaluated=0
    for (d,shared,b),counts in group.items():
        for k in range(1,len(d)+1):
            c=d[-k]
            m=sum(j+span>=c for j in d)
            predicted=0 if any(j+span>=c for j in shared) else tail(len(d),b,m)
            actual=F(sum(v for t,v in counts.items() if t>=k),sum(counts.values()))
            assert actual==predicted
            evaluated+=1
    print('span',span,'patterns',4**8,'groups',len(group),'tails',evaluated)
    # Larger relative B odds may be placed anywhere, independent of label configurations.
    best=defaultdict(int)
    for mask in range(256):
        masses=Counter()
        for B in range(1,255):
            b=B.bit_count()
            run=8-(255-B).bit_length()
            T=max(0,run-span)
            masses[b,T]+=1<<(B&mask).bit_count()
        for b in range(1,8):
            total=sum(masses[b,t] for t in range(8))
            for k in range(1,9):
                p=F(sum(masses[b,t] for t in range(k,8)),total)
                best[b,k]=max(p,best[b,k])
    for (b,k),p in best.items():
        assert p==tail(8,b,min(8,k+span),2)
    print('gamma=2 extreme configurations 256, tested maxima',len(best))
