# H2 • Independent battery audit, 2026-12-28 UTC

I used only protocol.md, raw.csv.gz and the supplied label definitions. The following independent computation comes from another AI agent in the same model family.

For each bin enumerate all triples of charge, discharge and idle counts satisfying the telemetry. Their multinomial coefficients multiply across bins. Discard profiles with nonzero final energy. At fixed gross counts, bin-start energies Eᵢ are determined. Bin i can attain high Hᵢ=Eᵢ+aUᵢ or low Lᵢ=Eᵢ−bVᵢ by putting the appropriate sign first. For distinct bins i,j those choices are compatible and attain Hᵢ−Lⱼ. For i=j the sharp difference is only max(aUᵢ,bVᵢ), since a subinterval cannot contain more of one sign than the entire bin, and grouping signs attains the bound. Taking the maximum over these ordered pairs then profiles gives capacity and also explains the danger of independent extrema. A peak at a boundary belongs to both bins by the closed-bin definition. The checking algorithm needs no explicit tick permutations other than scoring the archived witnesses.

This argument supports the proposed circular scan. Final drift zero lets an earlier high and later low use a rise through the cyclic seam. A boundary bin can place all its charge on the included side. With the same boundary bin the alternative including all other bins scores bVᵢ by cyclic balance. For fixed boundaries the score coefficients are a, 0 and a−b on boundaries, exterior and interior respectively. Transferring a unit to available higher-coefficient space proves greedy optimality. Feasible integer sums are contiguous by the independent per-bin intervals.

|a,b|Tested|Feasible|Edge-only underestimate count / largest|Independent overestimate count / largest|Overestimate with disjoint bins|
|---|---:|---:|---:|---:|---:|
|1,1|5824|552|482 / 4|5 / 2|0|
|2,3|5824|669|443 / 8|130 / 6|57|
|4,5|5824|484|386 / 16|129 / 5|100|
|3,5|5824|440|282 / 11|157 / 5|109|

All archived rows matched exactly, including multiplicities, masks, edge metrics and four witness objectives. For (3,5), 485 profiles allow a fractional gross charge under continuous caps but fail integrality. Of those, 88 still pass the sum of floored per-bin caps, isolating integrality from a simple cap-rounding effect. The raw evidence does not independently verify a particular optimized implementation or a continuous model. Real dispatch may impose ramp limits, fixed initial reserves and losses when idle. Independent extrema can be appropriate for a different decision problem in which the same initial reserve must work for every trace.

Run from this directory using `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3` on Python 3.10+.

~~~python
import csv,gzip
from collections import Counter
from itertools import product,accumulate
from math import comb,prod

designs=[(3,)*k for k in range(1,5)]+[(4,)*k for k in range(1,4)]+[(2,3,4,3)]
pairs=[(1,1),(2,3),(4,5),(3,5)]
rows={}
with gzip.open("raw.csv.gz","rt") as f:
    for r in list(csv.reader(f))[1:]:
        ns,a,b,A=tuple(map(int,r[0].split())),int(r[1]),int(r[2]),tuple(map(int,r[3].split()))
        key=(ns,a,b,A)
        assert key not in rows
        rows[key]=tuple(map(int,r[4:11]))
        ends=list(accumulate(ns,initial=0))
        for field,w in enumerate(r[11:]):
            assert len(w)==sum(ns)
            assert tuple(sum({"D":-1,"I":0,"C":1}[t] for t in w[i:j])
                         for i,j in zip(ends,ends[1:]))==A
            e=list(accumulate(({"D":-b,"I":0,"C":a}[t] for t in w),initial=0))
            assert e[-1]==0
            x=[e[i] for i in ends]
            assert (max(e)-min(e),max(x)-min(x),max(e),min(e))[field]==rows[key][field+1]

for a,b in pairs:
    counts=Counter()
    for ns in designs:
        for A in product(*(range(-n,n+1) for n in ns)):
            counts['tested']+=1
            k=len(ns)
            options=[[(c,d,comb(n,c)*comb(n-c,d)) for c in range(n+1)
                      for d in range(n+1-c) if c-d==z] for n,z in zip(ns,A)]
            states=[]
            for profile in product(*options):
                e=0
                bounds=[0]
                pos=[]
                neg=[]
                for u,v,_ in profile:
                    pos.append(e+a*u)
                    neg.append(e-b*v)
                    e+=a*u-b*v
                    bounds.append(e)
                if e:continue
                y=max((pos[i]-neg[j] if i!=j else max(a*profile[i][0],b*profile[i][1]))
                      for i in range(k) for j in range(k))
                states.append((prod(t[2] for t in profile),y,max(bounds)-min(bounds),pos,neg))
            if not states:
                if a<b:
                    lower=sum(max(z,0) for z in A)
                    upper=sum(n+z for n,z in zip(ns,A))/2
                    gross=b*sum(A)/(b-a)
                    if lower<=gross<=upper and not gross.is_integer():
                        counts['fractional']+=1
                        if gross<=sum((n+z)//2 for n,z in zip(ns,A)):
                            counts["fractional_with_integer_caps"]+=1
                continue
            counts['feasible']+=1
            t=sum(x[0] for x in states)
            r=max(x[1] for x in states)
            z=max(x[2] for x in states)
            h=max(max(x[3]) for x in states)
            l=min(min(x[4]) for x in states)
            hm=sum(1<<i for i in range(k) if any(x[3][i]==h for x in states))
            lm=sum(1<<i for i in range(k) if any(x[4][i]==l for x in states))
            assert rows.pop((ns,a,b,A))==(t,r,z,h,l,hm,lm)
            counts['miss']+=r>z
            counts['over']+=h-l>r
            counts['disjoint']+=h-l>r and not (hm&lm)
            counts['maxmiss']=max(counts['maxmiss'],r-z)
            counts['maxover']=max(counts['maxover'],h-l-r)
    print(a,b,counts)
assert not rows
~~~
