# C1 independent review · 2026-12-28 UTC

Only protocol.md, raw.csv.gz and family.csv were read before this assessment. I tested both archives and constructed the following proof from the stated challenge.

## Gap argument

Fix a nonempty class. Its pointwise largest cumulative profile U exists. Indeed, the finite maximum of discrete convex profiles is convex by evaluating at an index attaining the middle value, and nondecreasingness, endpoint conditions and cumulative intervals are preserved. Since H=(N−1)T−2 times the sum of interior cumulative coordinates, U minimizes H uniquely. Take any other profile X, and let indices a through b form a maximal block strictly below U. Both ends just outside this block agree with U. The sorted sample x associated with X satisfies

- x_a ≤ U_a−U_(a−1)−1.
- x_(b+1) ≥ U_(b+1)−U_b+1.

Consequently the entries of x at a and b+1 differ by at least two. Inside indices a through b+1 choose the **shortest** pair i<j whose difference x_j−x_i is at least two. Increment the smaller entry and decrement the larger. The inner neighboring constraints are preserved by shortestness, or by the two-unit separation for adjacent entries. The outer inequalities are preserved automatically. Exactly coordinates i through j−1 of X increase by one, so the result is feasible. H falls by 2(j−i). This bounds the gap below any realizable nonminimum H by 2(N−1).

If j−i=N−1, every interior entry is within one unit of both extremes. They must all equal x_1+1=x_N−1, and the transfer gives complete equality. A nonconstant integer sample at that same total must have at least one value above the integer mean and one below. The differences of the two extremes with each interior value sum to at least two and the extremes differ by at least two. Thus its H is at least 2(N−1). There is no ungrouped witness in that large gap. Any gap containing an ungrouped witness must therefore have width at most 2(N−2).

A false-positive rounded bin must sit between two successive constrained values, excluding both. Half-up bins are left-closed and right-open in H units. Exclusion forces a gap **strictly larger** than NT/q, proving the claimed sufficient threshold including equality. The bin endpoints at the physical limits cannot support interior false positives unless the same bracketing argument applies.

For the family, fix the first entry a ≤ b. Its contribution to H is T−Na. The remaining N−1 entries at a=b have equal integer mean u, so the first jump from this optimum is 2(N−2), achieved by lowering and raising one tail entry by one. At a<b the extra cost N(b−a) alone exceeds that jump if b−a≥2. If b−a=1 the tail cannot be constant and its H is at least N−2 by splitting at one adjacent strict increase. Thus smaller feasible first entries cannot fill the gap. This verifies the hardest case in the proposed construction.

## Reproduction

Run the following from projects/C1 using Python 3 with assertions enabled. It recomputes all small classes from Ferrers columns, evaluates all family rows from the feasible first entries, and verifies one larger witness by a separate recurrence over actual sorted values. For a height-h column the contribution to H is h(N−h) because precisely those pairs cross the column. The large-witness recurrence prunes only by the already accumulated differences and the exact cross contribution between chosen and remaining entries.

```python
import csv, gzip
from collections import defaultdict, Counter
from itertools import accumulate

def rnd(n,d,q):
    return (2*n*q+d)//(2*d)

def heights(t, cap):
    if t == 0:
        yield ()
    for h in range(1,min(t,cap)+1):
        for more in heights(t-h,h):
            yield (h,)+more

def ints(s):
    return tuple(map(int,s.split()))

rows = {}
with gzip.open('raw.csv.gz','rt') as f:
    for a in csv.DictReader(f):
        key = (int(a['N']),int(a['T']),int(a['resolution']),
               ints(a['ranks']),ints(a['shares']))
        assert key not in rows
        rows[key] = int(a['sample_count']),ints(a['numerators'])
print('classes',len(rows))
bad = Counter()
jumps = Counter()
for n in range(3,9):
    ranks = [(i,) for i in range(1,n)]+[tuple(range(1,n))]
    for t in range(1,25):
        support = defaultdict(list)
        for cols in heights(t,n):
            h = sum(c*(n-c) for c in cols)
            support[0,(),()].append(h)
            for q in (10,100):
                z = [rnd(sum(max(0,c+i-n) for c in cols),t,q)
                     for i in range(n)]
                for r in ranks:
                    support[q,r,tuple(z[i] for i in r)].append(h)
        all_h = set(support[0,(),()])
        for key, v in support.items():
            a = sorted(set(v))
            assert rows.pop((n,t)+key) == (len(v),tuple(a))
            for l,r in zip(a,a[1:]):
                assert r-l <= 2*(n-1)
                jumps[n,'all'] = max(jumps[n,'all'],r-l)
                if any(l < x < r for x in all_h):
                    assert r-l <= 2*(n-2)
                    jumps[n,'holes'] = max(jumps[n,'holes'],r-l)
            for q in (10,100):
                false = {rnd(x,n*t,q) for x in all_h if a[0]<=x<=a[-1]}
                false -= {rnd(x,n*t,q) for x in a}
                assert not false or n*t < 2*q*(n-2)
                bad[q] += len(false)
assert not rows
print('false bins',bad,'max jumps',jumps)

family = set()
with open('family.csv') as f:
    for row in csv.reader(f):
        if row[0]=='q':
            continue
        item = tuple(map(int,row))
        assert item not in family
        family.add(item)
print('family',len(family))
selected = []
for q in (10,100):
    for n in range(4,21):
        for b in range(1,21):
            for u in range(b+3,1+(240-b)//(n-1)):
                t = b+(n-1)*u
                s = rnd(b,t,q)
                feasible = [a for a in range(t//n+1) if rnd(a,t,q)==s]
                if max(feasible)!=b:
                    continue
                x = [b+1,u-2]+[u]*(n-3)+[u+1]
                assert sum(x)==t and x==sorted(x)
                h = sum(abs(i-j) for i in x for j in x)//2
                left = t-n*b
                right = left+2*(n-2)
                assert h==left+2*(n-3)
                z = rnd(h,n*t,100)
                fail = int(rnd(left,n*t,100)<z<rnd(right,n*t,100))
                family.remove((q,n,t,b,u,s,min(feasible),left,right,h,z,fail))
                if fail and s and len(feasible)>1:
                    selected.append((q,n,t,b,u,s,z,left,right))
assert not family
print('strong witnesses',len(selected))
q,n,t,b,u,s,z,left,right = min(selected,key=lambda a:a[2])
print('example',q,n,t,b,u,s,z,left,right)

def check(prefix,remaining,within):
    m = n-len(prefix)
    bound = within + len(prefix)*remaining - m*sum(prefix)
    if bound>right:
        return
    if m==0:
        if remaining==0:
            yield within
        return
    for val in range(prefix[-1] if prefix else 0,1+remaining//m):
        if not prefix and rnd(val,t,q)!=s:
            continue
        yield from check(prefix+[val],remaining-val,within+sum(val-v for v in prefix))

assert set(check([],t,0))=={left,right}
print('verified')
```

## Assessment

The check matched 29,836 classes and 3,994 family rows. False (class,bin) counts were 32 at tenths and 4,482 at hundredths. The two upper constants were attained at all N=4..8, and no hole containing an ungrouped value was seen at N=3. There were 37 positive-share, multiple-first-entry family witnesses. At N=4,T=17 the first share rounds to 0.1 for first entries 1 or 2. The first two constrained H are 9 and 13. The ungrouped sample (3,3,5,6) has H=11, whose hundredth bin is 0.16 and cannot occur under the release.

The proof uses independent closed integer intervals on cumulative totals. Simultaneous rounding adjustments, variable totals, weights or changing the normalization require new arguments. Frequency among enumerated classes is not a false-positive rate for official releases. The checks do not establish novelty or validate a particular solver's internal reconstruction logic. Both the exact bin convention and the ungrouped support filter should remain explicit.
