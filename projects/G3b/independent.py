"""G3b review. Generate necklaces directly and use unordered shorter chords."""
import csv
from itertools import combinations,accumulate
from math import comb,gcd
from pathlib import Path


def words(n,k,h):
    # Generate lexicographically minimal rotations as periodic Lyndon prefixes.
    a = [h]*(k+1)

    def step(i, period, remain):
        if i>k:
            if remain==0 and k%period==0:
                word = tuple(a[1:])
                reverse = word[::-1]
                if all(reverse[b:]+reverse[:b]>=word for b in range(k)):
                    yield word
            return
        first = a[i-period]
        end = remain-(k-i)*h
        for v in range(first,end+1):
            a[i] = v
            yield from step(i+1,period if v==first else i,remain-v)
    yield from step(1,1,n)


def chord(g):
    n = sum(g)
    distances = [0]*(n//2)
    for x,y in combinations(accumulate((0,)+g[:-1]),2):
        distances[min(y-x,n-y+x)-1] += 1
    return tuple(distances)


def motifs():
    for h in range(1,6):
        for s in range(2,13):
            k = s*s
            cell = 2*h+1
            n = 2*k*cell
            block = {j*(s+1)+i for j in range(s) for i in range(s)}
            profiles = []
            for offsets in (block,set(range(2*k))-block):
                a = sorted(i*cell+u for i in offsets for u in (0,h))
                assert gcd(n,*[x-a[0] for x in a])==1 and 2*len(a)<n
                g = tuple(y-x for x,y in zip(a,a[1:]+[a[0]+n]))
                assert min(g)>=h
                profiles.append((chord(g),max(g)))
            assert profiles[0][0]==profiles[1][0]
            assert abs(profiles[0][1]-profiles[1][1])==cell*(s-1)**2


def main():
    pending = {(h,k) for h in range(1,5) for k in range(2,12-h)}
    deviations = []
    completed = total = 0
    with Path(__file__).with_name('raw.csv').open() as f:
        for row in csv.DictReader(f):
            h,k,n = (int(row[v]) for v in ('h','k','N'))
            assert n==2*h*k
            pending.remove((h,k))
            assert comb(n-k*h+k-1,k-1)==int(row['compositions'])
            full,short = {},{}
            count = 0
            for g in words(n,k,h):
                count += 1
                d = bytes(chord(g))
                for classes,signature in ((full,d),(short,d[:2*h-1])):
                    v = max(g)
                    lo,hi = classes.get(signature,(n,0))
                    classes[signature] = min(lo,v),max(hi,v)
            total += count
            assert count==int(row['orbits'])
            L = max(h*(k+1-r-(k+r-1)//r) for r in range(1,k+1))
            U = max(h*(k+1-r)-(h*k+r-1)//r for r in range(1,k+1))
            for classes,prefix in ((full,''),(short,'short_')):
                spans = [hi-lo for lo,hi in classes.values()]
                assert len(spans)==int(row[prefix+'classes'])
                assert sum(v>0 for v in spans)==int(row[prefix+'positive'])
                assert max(spans)==int(row[prefix+'maximum'])
                g1,g2 = (tuple(map(int,row[prefix+key].split())) for key in ('small_gaps','large_gaps'))
                for g in (g1,g2):
                    assert sum(g)==n and len(g)==k and min(g)>=h
                size=2*h-1 if prefix else n//2
                assert chord(g1)[:size]==chord(g2)[:size]
                assert max(g2)-max(g1)==max(spans)
                assert L<=max(spans)<=U
                if not prefix and L!=max(spans):
                    deviations.append((h,k,L,max(spans)))
            completed += 1
    assert not pending
    motifs()
    print(completed, 'rows,', total, 'orbits. Deviations from L:', deviations)


if __name__=='__main__':
    main()
