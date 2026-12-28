"""Post hoc check of the two-branch deduction against the registered solver."""
from itertools import product
from fractional import F,solve,intersect,union
import csv

def reduced(bits,n):
    D=len(bits)
    times=[[t for t,v in enumerate(bits) if v&(1<<i)] for i in range(n)]
    active=[i for i,v in enumerate(times) if v]
    if not active:return [(F(-8),F(8),True,True)]
    p,q=min(active),max(active)
    if len(active)!=q-p+1:return []
    L,U,M,V=[],[],[],[]
    for i in active:
        f,l=times[i][0],times[i][-1]
        if len(times[i])!=l-f+1:return []
        if f:L.append((f-1,i))
        if l<D-1:V.append((l+1,i))
        U.append((f,i))
        M.append((l,i))
    pieces=[]
    for end,start in [(p-1,q+1),(q+1,p-1)]:
        left=L+([(D-1,start)] if 0<=start<n else [])
        right=V+([(0,end)] if 0<=end<n else [])
        x=intersect([(left,U,0),(M,right,0),(left,right,1),(M,U,-4)])
        # Opposite sign is impossible if either exterior neighbor is present.
        # With both absent the two tests coincide and no split is needed.
        if x:pieces.append(x)
    return union(pieces)


def check(m,n):
    got=reduced(m,n)
    assert got==solve(m,n)[0]
    assert len(got)<=2
    if m[0] and m[-1] and len(m)>=5:
        assert len(got)<=1
        for a,b,_,_ in got:assert a>=0 or b<=0


if __name__=='__main__':
    for m in product(range(8),repeat=4):check(m,3)
    for row in csv.DictReader(open('handoffs.csv')):check(tuple(map(int,row['masks'].split())),3)
    print('reduced solver agreed on 4096 + 810 masks')
    # Post-review row comparison against the reviewer's independently
    # generated intervals, archived after the original aggregate check.
    from synthetic_check import intervals,enumerate_delays
    t,r=enumerate_delays(4)
    seen=set()
    for row in csv.DictReader(open('four_day.csv')):
        m=tuple(map(int,row['masks'].split()))
        assert m not in seen and row['intervals']==intervals(t,r[m])
        seen.add(m)
    assert len(seen)==4096
    print('all four-day rows agree with independent reviewer algorithm')
