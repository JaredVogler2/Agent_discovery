"""Separate all-pairs closure and bit-parallel interval audit."""
from collections import Counter
from itertools import combinations,product
from functools import reduce
from operator import and_

def audit(n):
    vertices=range(n)
    every=list(combinations(vertices,2))
    cuts=range(1,1<<n)
    full=(1<<n)-1
    boxes=list(product(((1,1),(3,3),(0,4)),repeat=n))
    bank=(1<<len(boxes))-1
    scale=n+1
    # Bits represent labeled interval assignments. An arc i -> j with cost r
    # requires lower[j] <= upper[i] + r after path closure.
    allowed={}
    for i,j in product(vertices,repeat=2):
        for r in range(-n,2*scale+1):
            allowed[i,j,r]=sum(1<<k for k,b in enumerate(boxes)
                               if scale*(b[j][0]-b[i][1])<=r)

    counts=Counter()
    for flags in product([False,True],repeat=len(every)):
        pairs=[ij for ij,v in zip(every,flags) if v]
        edges=pairs+[(j,i) for i,j in pairs]
        def closure(block=()):
            d=[[0 if i==j else 1000 for j in vertices] for i in vertices]
            for i,j in edges:d[i][j]=2*scale
            for i,j in block:d[j][i]=-1
            for k in vertices:
                for i in vertices:
                    for j in vertices:
                        d[i][j]=min(d[i][j],d[i][k]+d[k][j])
            return d
        dist=max(map(max,closure()))
        if dist>=1000:continue
        diameter=dist//(2*scale)
        def feasible(block):
            d=closure(block)
            assert all(d[i][i]==0 for i in vertices)
            return reduce(and_,(allowed[i,j,d[i][j]] for i,j in product(vertices,repeat=2)
                                if d[i][j]<2*scale),bank)
        individual={edge:feasible([edge]) for edge in edges}
        jointly={}
        separate={}
        for s in cuts:
            cross=[(i,j) for i,j in edges if s>>i&1 and not s>>j&1]
            jointly[s]=feasible(cross)
            separate[s]=reduce(and_,(individual[e] for e in cross),bank)
            assert not jointly[s]&~separate[s]
        assert (jointly!=separate)==(diameter>=3)
        no_min=gap=solo_min=solo_gap=0
        for src in cuts:
            supersets=[s for s in cuts if (s&src)==src]
            def forced(table):
                return [reduce(and_,(bank^table[s] for s in supersets if not s>>i&1),bank)
                        for i in vertices]
            I=forced(jointly)
            F=forced(separate)
            mismatch=0
            for x,y in zip(I,F):
                assert not y&~x
                mismatch|=x^y
            attained=0
            for s in supersets:
                mask=jointly[s]
                for i in vertices:
                    if s>>i&1:mask&=I[i]
                attained|=mask
            gap+=mismatch.bit_count()
            no_min+=(bank^attained).bit_count()
            if src.bit_count()==1:
                solo_gap+=mismatch.bit_count()
                solo_min+=(bank^attained).bit_count()
        assert bool(no_min)==(diameter>=3)
        counts[diameter,'graphs']+=1
        for key,v in [('gap',gap),('no_min',no_min),('solo_gap',solo_gap),('solo_no_min',solo_min)]:
            counts[diameter,key]+=v
    for d in range(n):
        if counts[d,'graphs']:
            print(n,d,*[counts[d,k] for k in ('graphs','gap','no_min','solo_gap','solo_no_min')])

print('vertices diameter graphs gap no_min solo_gap solo_no_min')
for n in range(1,6):audit(n)
