"""Structural verification of all clause paths, then direct source to target search."""
from collections import Counter
import gzip,json,itertools
from pathlib import Path

results=Counter()
covered=set()
for row in gzip.open(Path(__file__).with_name('graphs.jsonl.gz')):
    r=json.loads(row)
    n=r['variables']
    assert (n,r['mask']) not in covered
    covered.add((n,r['mask']))
    A=r['owners']
    B=r['boxes']
    assert len(A)==len(B) and B[:2]==[[6*n]*2,[0]*2]
    edges=r['edges']
    adj=[set() for _ in B]
    for i,j in edges:
        assert i!=j and i not in adj[j]
        adj[i].add(j)
        adj[j].add(i)
    hubs=set(range(2,n+2))
    def base(i):return 6*(n-i)+1
    for j in hubs:
        assert A[j]==j-1
        b=base(j-1)
        assert B[j]==[b+1,b+3]
        assert all(A[k]==j-1 for k in adj[j])
    seen={0,1}|hubs
    recovered=[]
    for second in adj[0]:
        u,v=0,second
        clause=[]
        while v!=1:
            assert v not in seen
            seen.add(v)
            (w,)=(adj[v]-hubs-{u})
            if A[v]:
                i=A[v]
                b=base(i)
                assert adj[v]&hubs=={i+1}
                if B[v]==[b+3,b+5]:
                    assert B[u]==[b+4]*2 and B[w]==[b+3]*2
                    clause.append(i)
                else:
                    assert B[v]==[b-1,b+1]
                    assert B[u]==[b+1]*2 and B[w]==[b]*2
                    clause.append(-i)
            else:
                assert B[v][0]==B[v][1] and not adj[v]&hubs
                if not A[u]:assert 0<=B[u][0]-B[v][0]<=2
            u,v=v,w
        assert not A[u] and 0<=B[u][0]<=2
        assert clause and sorted(set(map(abs,clause)))==list(map(abs,clause))
        recovered.append(clause)
    assert seen==set(range(len(B)))
    assert sorted(recovered)==sorted(r['formula'])
    sat=False
    for ass in itertools.product([False,True],repeat=n):
        truth=all(any(ass[abs(i)-1]==(i>0) for i in C) for C in recovered)
        H=[z[ass[i-1] if i else 0] for z,i in zip(B,A)]
        assert all(abs(H[a]-H[b])<=2 for a,b in edges)
        active={0}
        todo=[0]
        while todo:
            j=todo.pop()
            for k in adj[j]-active:
                if H[j]>=H[k]:
                    active.add(k)
                    todo.append(k)
        assert truth==(1 not in active)
        results[n,'assignments']+=1
        results[n,'avoid']+=truth
        sat |= truth
    results[n,'formulas']+=1
    results[n,'satisfiable']+=sat
assert covered==set(itertools.product((2,3),range(256)))
print(results)
