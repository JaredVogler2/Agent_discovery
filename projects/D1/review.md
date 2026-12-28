# D1 independent review • 2026-12-28 UTC

I saw the hypothesis, proposed proof, protocol and raw CSV before the team's interpretation or code. This is a separate AI review using the same model family. I find the proof correct under the stated finite-set assumptions.

## Adversarial checks on the construction

Write qᵢ = G−rᵢ for absences. Every species with at least one absence has at most n−1 absences and at least one gain. Thus the pooled part of the bound is equivalently K = max(max qᵢ, ceil(sum qᵢ/(n−1))). No fractional species can supply the rounding remainder. At n=4, G=4 and all sizes 1, the largest deficit alone forces only 3 gains. Total absences force 4. A sequence of distinct singletons attains 4 even though V is zero.

The possible obstruction is that prescribed edge overlaps might not extend to a closed assignment. The construction avoids this. Once p universal labels are set aside, residual sizes are between 0 and K with sum at least K. If positive throughout, the floor for p forces their sum to be at most K+n−2. Removing the other n−2 positive entries makes each adjacent sum at most K. Otherwise, starting from a zero, either all upper capacities equal destination sizes or one reaches a first overfull edge. Accumulated capacity through its source is at least that source size, and the next capacity makes up the rest of K. Integer gains totaling K therefore exist whenever V≤K. The new left endpoint advances by a nonnegative loss no greater than the old size. The old left through new right spans at most K. Half-open endpoints preclude any spurious intersection after reduction modulo K, including at equality. The gained intervals tile a revolution, so every label appears. For V>K, all-positive residuals are impossible by summing the destination sizes less one over all edges. Starting from zero prevents any need to reconcile the identities of a nonempty initial set. Unused labels are absent from the current set, hence can always be added first until exhausted. K=0, including G=0, needs no modular arithmetic.

A separate open-path result is min gains = max(sum of positive steps along the path, G−r₀). To see attainability, sum upper capacities min(rᵢ₊₁,G−rᵢ). If all adjacent sums are at most G the sum is S−r₀. Otherwise capacities up to the first overfull source i sum to at least rᵢ−r₀ and the next contributes G−rᵢ. Choose gains totaling the bound within their integer intervals, remove the required number of current labels, and add labels absent **before** the step, prioritizing never-seen labels. No closing condition remains. The difference from the cyclic minimum compares two optimized objectives and need not equal the closing gain for an arbitrary realized arrangement.

## Independent check

A labeled dynamic program fixes only the initial subset by relabeling symmetry. It minimizes the two objectives separately over every possible next subset, remembering the union already seen. Every missing label is rejected at termination. The sentinel 100 exceeds the maximum possible 24 gains in this test. All 25,849 feasible tuples appear exactly once and match both optima and both formulas. The cyclic bound improves V in 2,825 cases, with maximum increase 4. The path optimum is smaller in 11,285. These frequencies depend on the enumeration and have no ecological sampling interpretation.

Seasonal observations need not form a cycle. The last-to-first comparison may be an artificial closure, and changes in detectability can produce apparent gains. No persistence, colonization mechanism or biological turnover rate is identified. Mathematical correctness does not resolve priority.

Run from this directory under Python 3.10+ with `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3`. Columns are n, G, feasible count, strict improvements over V, strict reductions for paths, and maximum improvement over V.

~~~python
from functools import cache
from itertools import product
from collections import defaultdict
import csv

rows={}
for n,g,r,c,p in list(csv.reader(open('raw.csv')))[1:]:
    key=(int(n),int(g),tuple(map(int,r.split())))
    assert key not in rows
    rows[key]=(int(c),int(p))
for g in range(5):
    U=(1<<g)-1
    groups=[[x for x in range(U+1) if x.bit_count()==i] for i in range(g+1)]
    @cache
    def best(initial,current,seen,rest):
        if not rest:
            if seen!=U:
                return 100,100
            return (initial&~current).bit_count(),0
        c=p=100
        for nxt in groups[rest[0]]:
            a,b=best(initial,nxt,seen|nxt,rest[1:])
            gain=(nxt&~current).bit_count()
            c=min(c,a+gain)
            p=min(p,b+gain)
        return c,p
    for n in range(3,7):
        count=strict=diff=mx=0
        for r in product(range(g+1),repeat=n):
            if sum(r)<g:continue
            start=groups[r[0]][0]
            c,p=best(start,start,start,r[1:])
            assert (c,p)==rows.pop((n,g,r))
            vp=sum(max(0,b-a) for a,b in zip(r,r[1:]))
            v=vp+max(0,r[0]-r[-1])
            assert p==max(vp,g-r[0])
            assert c==max(v,g-min(min(r),(sum(r)-g)//(n-1)))
            count+=1
            strict+=c>v
            diff+=c>p
            mx=max(mx,c-v)
        print(n,g,count,strict,diff,mx)
assert not rows
~~~
