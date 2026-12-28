"""Full 4-by-3 grid with row totals two. Verify using a separately defined peak test."""
import csv
import itertools
from collections import Counter
import numpy as np
from optimize import solve
from orders import anchored,valid,status,direction


def peak(seq):
    return any(seq[:j+1]==sorted(seq[:j+1]) and seq[j:]==sorted(seq[j:],reverse=True)
               for j in range(len(seq)))


def triple(X):
    for a,b,c in itertools.permutations(X,3):
        bc=all(peak([i,j,k]) and peak([i,k,j]) for i,j,k in zip(a,b,c))
        assert bc==all(i<=min(j,k) or j==k for i,j,k in zip(a,b,c))
        if bc:
            assert any(j==k for j,k in zip(b,c))


def main():
    items=[x for x in itertools.product(range(3),repeat=3) if sum(x)==2]
    tables=list(itertools.product(items,repeat=4))
    states=[]
    for X in tables:
        triple(X)
        S=[o for o in anchored if all(peak([t[i] for i in o]) for t in zip(*X))]
        assert valid(X)==S
        states.append(status(S))
    a=np.array(tables)
    print(Counter(states))
    counts=Counter()
    with open('synthetic.csv','w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow('id state possible forced'.split())
        for i,(X,st) in enumerate(zip(tables,states)):
            if st not in ('BC','CB'):
                out.writerow([i,st,'',''])
                continue
            costs=np.abs(a-a[i]).sum(axis=(1,2))//2
            ans=[]
            for force in (False,True):
                accepts=(st[::-1],) if force else (st[::-1],'both')
                optimum=min(c for c,d in zip(costs,states) if d in accepts)
                lb,k,_,_=solve(X,st,force)
                assert lb==k==optimum
                ans.append(k)
            counts[tuple(ans)]+=1
            out.writerow([i,st,*ans])
    print(counts)


if __name__=='__main__':
    main()
