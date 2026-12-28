"""Minimum number of radial arrival laws on a regular ring. Integer comparisons."""
from functools import lru_cache
from itertools import combinations

@lru_cache(None)
def geometry(n):
    # Units pi/(2n). Receiver bearings are 4*i and sector centers 2*z+1.
    dist=[[min((2*z+1-4*i)%(4*n),(4*i-2*z-1)%(4*n))
           for i in range(n)] for z in range(2*n)]
    order=[sorted(range(n),key=row.__getitem__) for row in dist]
    assert all(len(set(row))==n for row in dist)
    closer=[[sum(1<<k for k,row in enumerate(dist) if row[i]<row[j])
             for j in range(n)] for i in range(n)]
    return order,closer

def arcs(lo,hi):
    n=len(lo)
    closer=geometry(n)[1]
    allmask=(1<<(2*n))-1
    result=[]
    for i,b in enumerate(hi):
        mask=allmask
        for j,a in enumerate(lo):
            if a>b:
                mask &= closer[i][j]
        assert mask
        result.append(mask)
    return result

def pierce(masks):
    size=2*len(masks)
    full=(1<<size)-1
    if all(m==full for m in masks):
        return [0]
    # Fix one hit in a smallest arc. Remaining arcs cannot wrap across that hit.
    m0=min(masks,key=int.bit_count)
    best=None
    while m0:
        bit=m0&-m0
        m0 ^= bit
        z=bit.bit_length()-1
        selected=[z]
        remaining=[]
        for m in masks:
            if bit&m:
                continue
            rotated=((m>>z)|(m<<(size-z)))&full
            end=rotated.bit_length()-1
            start=(rotated&-rotated).bit_length()-1
            assert rotated.bit_count()==end-start+1
            remaining.append((end,start))
        last=0
        for end,start in sorted(remaining):
            if last<start:
                selected.append((end+z)%size)
                last=end
        if best is None or len(selected)<len(best):
            best=selected
        if len(best)==1:
            break
    return best

def lower_profiles(lo):
    n=len(lo)
    vals=[]
    for seq in geometry(n)[0]:
        profile=[None]*n
        level=lo[seq[0]]
        for i in seq:
            level=max(level,lo[i])
            profile[i]=level
        vals.append(profile)
    return vals

def witness(lo,hi,hits):
    order=geometry(len(lo))[0]
    fitted=[max(hi)+1]*len(lo)
    for z in hits:
        level=lo[order[z][0]]
        for i in order[z]:
            level=max(level,lo[i])
            fitted[i]=min(fitted[i],level)
    assert all(a<=x<=b for a,b,x in zip(lo,hi,fitted))
    return fitted

def exhaustive(lo,hi):
    # Direct enumeration in fitted-arrival space. Include boundary directions
    # by grouping equal distances in an independent geometric ordering.
    n=len(lo)
    options=set()
    for z in range(4*n):
        distance=[min((z-4*j)%(4*n),(4*j-z)%(4*n)) for j in range(n)]
        profile=[max(lo[j] for j in range(n) if distance[j]<=d) for d in distance]
        options.add(tuple(profile))
    options.add((max(lo),)*n)
    for k in range(1,n+1):
        for selected in combinations(options,k):
            if all(min(v)<=b for v,b in zip(zip(*selected),hi)):
                return k
    raise AssertionError('nonempty singleton cover always exists')

def runs(lo,hi):
    best=1
    for t in set(hi):
        known=[b<=t for a,b in zip(lo,hi) if b<=t or a>t]
        best=max(best,sum(x and not known[i-1] for i,x in enumerate(known)))
    return best
