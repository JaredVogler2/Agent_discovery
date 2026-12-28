# Independent G3 review · 2026-12-28 UTC

The review used only protocol.md and raw.csv before assessment. I checked the mechanism by counting boundary crossings and used a separate finite-state recursion over prefixes to verify all reported extrema, class sizes and both witnesses. The recursion records the initial three bits, final three bits, occupancy and internal upward transitions. It merges prefixes sharing these data by adding multiplicities and retaining both extreme costs. Future additions have the same incremental cost for all prefixes in a state. The last three windows close the record. This allows independent verification of the CSV without enumerating all labeled records or relying on a formula for autocorrelation.

## Argument

Let D(j) count positions where a bit differs from the bit j steps later. Expanding the four-window square and collecting distances gives H = 16M − 3D(1) − 2D(2) − D(3), valid also at N=4 because directed distances are counted with multiplicity. Write a boundary bit at every change. A comparison j steps apart tests odd parity of the j intervening boundary bits. For three bits, parity equals their sum minus twice the sum of pair products plus four times their triple product. Thus

- D(1) = 2R.
- D(2) = 4R − 2S.
- D(3) = 6R − 4S − 2(T + A) + 4A. Outer boundary pairs are either two steps apart with no intervening boundary (a doubleton) or a triple (two singleton runs meeting one another).

This gives the proposed identity. To check the optimization, think of singletons as selected vertices of the alternating run cycle. Among x and y selected vertices of each color, at most twice the smaller count of edges can have both ends selected. For unequal counts, put the smaller class in an uninterrupted block of same-color positions and include all its neighbors in the larger class. Equal positive proper counts cannot saturate degrees in a connected cycle, and a single consecutive block misses exactly one edge. Empty and fully selected classes satisfy the uncorrected bound. For the minimum, zero adjacent pairs are attainable if x+y<R by selecting the smaller color consecutively among same-color positions and avoiding its neighbors. At equality, independence of half the cycle forces one entire color by alternation. If both colors occur, choose the same block construction and use just one boundary neighbor to achieve one adjacent pair. Above half, apply the below-half construction to the unselected vertices and subtract edges incident to them. The R=1 two-edge case follows by direct inspection.

For fixed C, feasible s lie between max(0,2R−C) and R−1 if C>R, with only s=R for C=R. For fixed s, distribute C−(2R−s) surplus units over nonsingletons. Minimizing t spreads surplus until every eligible doubleton has grown. Maximizing t concentrates surplus on one eligible run. This gives the two proposed t functions. Increasing s by one drops minimum t by at most two and maximum t by at most two. Both adjacency extrema rise by at most two because adding one vertex to a selection adds zero to two induced edges, and conversely one can remove a vertex. Therefore 4S+T−A cannot decrease along either optimized envelope. This suffices for endpoint attainment, even when optimal choices tie.

## Reproduction

From projects/G3 run the following standard-library Python code, with assertions enabled.

```python
import csv
from itertools import product

def merge(d, key, number, lo, hi, added):
    a,b,c = d.get(key, (0, 10**6, -1))
    d[key] = (a+number, min(b, lo+added), max(c, hi+added))

def endpoints(n,m,r):
    if r == 0:
        return (16*m,16*m)
    low, high = [], []
    for c in (m,n-m):
        s = max(0,2*r-c)
        low.append((s,max(0,3*r-2*s-c)))
        s = r-int(c>r)
        high.append((s,r-s-int(c>2*r-s)))
    (x,t),(y,u) = low
    left = 4*(x+y)+t+u-2*min(x,y)+int(0<x==y<r)
    (x,t),(y,u) = high
    right = 4*(x+y)+t+u-2*max(0,x+y-r)-int(x+y==r and x*y>0)
    return (16*m-20*r+2*left,16*m-20*r+2*right)

states = {(b,b,sum(b),sum(x<y for x,y in zip(b,b[1:]))):(1,0,0)
          for b in product((0,1),repeat=3)}
results = {}
for n in range(4,18):
    nxt = {}
    for (first,last,m,r), values in states.items():
        for bit in (0,1):
            key = first,last[1:]+(bit,),m+bit,r+(last[-1]<bit)
            merge(nxt,key,*values,(sum(last)+bit)**2)
    states = nxt
    for (first,last,m,r), values in states.items():
        line = last+first
        close = sum(sum(line[k:k+4])**2 for k in range(3))
        key = n,m,r+(last[-1]<first[0])
        merge(results,key,*values,close)

print(len(results),sum(v[0] for v in results.values()))
with open('raw.csv') as f:
    for row in csv.DictReader(f):
        key = n,m,r = tuple(int(row[k]) for k in ('N','M','R'))
        expected = tuple(int(row[k]) for k in ('records','min_H','max_H'))
        assert results.pop(key) == expected
        assert endpoints(*key) == expected[1:]
        for name,target in zip(('min_word','max_word'),expected[1:]):
            v = list(map(int,row[name]))
            assert len(v)==n and sum(v)==m and set(v)<={0,1}
            assert sum(v[i-1]<v[i] for i in range(n))==r
            d = [sum(v[i]!=v[i-j] for i in range(n)) for j in (1,2,3)]
            assert 16*m-3*d[0]-2*d[1]-d[2]==target
assert not results
print('Verified')
```

## Assessment and objections

All 469 classes comprising 262,128 words passed. No algebraic counterexample found. The CSV cannot by itself audit per-word test logs, rotations under nonwrapping windows or a specific constructive algorithm. The independent check establishes the extrema and verifies the supplied witnesses. The argument does not imply that integers between the endpoints occur. H has fixed parity and complementing a record shifts H by a deterministic amount. Neither rotations nor complementary classes constitute independent field samples. Four windows in a short circular record have substantial overlap. Climate relevance would require a defensible rationale for wrapping, thresholds and seasonality. The contribution worth further scrutiny is the sharp endpoint optimization. No independent novelty clearance was attempted here.
