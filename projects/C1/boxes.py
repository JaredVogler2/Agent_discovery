"""Check sharp-gap implications across arbitrary cumulative boxes."""
from itertools import accumulate
from bisect import bisect_left,bisect_right
from functools import cache


@cache
def parts(t,n):
    if n==0:
        return ((),) if not t else ()
    # Subtract one unit from the entire positive suffix in each partition.
    if t==0:
        return ((0,)*n,)
    return tuple((0,)*(n-k)+tuple(1+x for x in tail)
                 for k in range(1,min(n,t)+1) for tail in parts(t-k,k))


def check(n,t):
    records=[]
    for v in parts(t,n):
        assert sum(v)==t and tuple(sorted(v))==v and len(v)==n
        a=tuple(accumulate(v))[:-1]
        h=(n-1)*t-2*sum(a)
        records.append((h,a))
    records.sort()
    assert len(set(records))==len(records)
    scores,x=zip(*records)
    masks=[]
    for col in zip(*x):
        by_value=[0]*(t+1)
        for j,k in enumerate(col):
            by_value[k]|=1<<j
        ge=list(accumulate(by_value[::-1],int.__or__))[::-1]
        le=list(accumulate(by_value,int.__or__))
        masks.append([[ge[min(i,j)] & le[max(i,j)] for j in range(t+1)] for i in range(t+1)])
    low=[bisect_left(scores,h) for h in scores]
    high=[bisect_right(scores,h) for h in scores]
    unequal=critical=failures=within_fail=largest=0
    for i,(h,a) in enumerate(records):
        unequal+=len(records)-high[i]
        start=bisect_right(scores,h+2*(n-2))
        for j in range(start,len(records)):
            gap=scores[j]-h
            interior=low[j]>high[i]
            if gap<=2*(n-1) and not interior:
                continue
            b=x[j]
            candidates=(1<<low[j])-(1<<high[i])
            for k,mask in enumerate(masks):
                candidates &= mask[a[k]][b[k]]
                if not candidates:
                    break
            if not critical:
                direct=sum(1<<idx for idx,(s,z) in enumerate(records) if h<s<scores[j]
                           and all(min(u,v)<=w<=max(u,v) for u,v,w in zip(a,b,z)))
                assert direct==candidates
            critical+=1
            if not candidates:
                failures+=gap>2*(n-1)
                within_fail+=int(interior)
                largest=max(largest,gap)
                print('Counterexample',n,t,a,b,h,scores[j])
    print(n,t,len(records),unequal,critical,failures,within_fail,largest)
    return failures+within_fail


if __name__=='__main__':
    print('N T samples unequal critical fail_any fail_within largest_violation_width')
    errors=sum(check(n,t) for n in range(3,9) for t in range(25,29))
    assert not errors
