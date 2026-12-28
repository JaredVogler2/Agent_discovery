# Independent review of G2 • 2026-12-28 UTC

I saw only the protocol, label definitions and evidence.csv.gz before assessing these findings. This is independent AI analysis within the same model family.

For a fixed scheduled offset, the moving exposure index n visits all pairs of residues modulo P,Q whose components agree modulo c, by the generalized Chinese remainder theorem. Each class is therefore a Cartesian product of two sets of values. A line of finite strictly positive slope contains such a product only when both sets are singletons. Conversely, if all singleton pairs across offsets and classes lie on the same such line then every observed pair lies on it. This remains true when one exposure is as long as the shorter period. A single observed pair admits many positive slopes.

Under full coverage the q-template's first harmonic is nonzero. A cyclic box of length d and a summing filter of length e each have nonvanishing geometric sums at a primitive q-th root because 0<d,e<q. Translation changes only the phase. Thus its least period is q, impossible for any affine image of a p-periodic record with p<q. This also distinguishes full coverage when e=p.

I independently calculated centered cross-products over a common cycle. Two zero variances certify a flat pair. Otherwise equality in Cauchy–Schwarz with positive covariance is necessary and sufficient. I verified the within-class flag separately by checking invariance after c observation cycles at each offset. All 549,780 grid rows and the additional stress row agree, including uniqueness and coverage checks. The within-class rule alone accepts 11,733 distinguishable pairs. Restricting both exposures to have disjoint starts and occupied ticks across schedule repetitions still gives 54 cases A→D and 48 D→A for e=1→2. No nonconstant alias appears at e=3 on this grid. The stress pair is distinguishable over 2,044,234 paired observations versus 4,044 individually indexed samples for a full grouped scan.

Dense grids of masks overrepresent schedules with many offsets. These counts are not transit occurrence rates. Phase fitting across all alternatives, exposure timestamps relative to a real transit edge, noise tolerance and finite mission truncation each need their own analysis. In particular exact rejection need not imply practically significant mismatch. CRT compatibility and positive linear dependence are standard facts, so originality requires checking related alias criteria in periodic sampling and transit modeling.

Run with Python 3.10+ in this directory using `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3`.

~~~python
import csv,gzip
from functools import lru_cache
from collections import Counter
from math import lcm,gcd

@lru_cache(256)
def moments(W,p,q,i,j,d,e):
    c=gcd(p//gcd(p,W),q//gcd(q,W))
    def signal(period,phase):
        a=[int((k-phase)%period<d) for k in range(period)]
        return [sum((a+a)[k:k+e]) for k in range(period)]
    a,b=signal(p,i),signal(q,j)
    stats=[]
    for w in range(W):
        n=x=y=xx=yy=xy=0
        invariant=True
        for t in range(w,lcm(p,q,W),W):
            u,v=a[t%p],b[t%q]
            if u!=a[(t+c*W)%p] or v!=b[(t+c*W)%q]:
                invariant=False
            n+=1;x+=u;y+=v;xx+=u*u;yy+=v*v;xy+=u*v
        stats.append((n,x,y,xx,yy,xy,int(not invariant)))
    return stats

cases=set()
counts=Counter()
changes=Counter()
with gzip.open('evidence.csv.gz','rt') as f:
    rows=csv.reader(f)
    next(rows)
    for row in rows:
        W,h,p,q,i,j,d,e=map(int,row[:8])
        key=(W,h,p,q,i,j,d)
        assert key+(e,) not in cases
        cases.add(key+(e,))
        assert (2<=W<=6 and 0<h<2**W and 2<=p<q<=9 and 0<=i<p and 0<=j<q
                and 1<=d<=min(2,p-1) and 1<=e<=min(3,p)) or key+(e,)==(7,9,1009,1013,0,0,2,3)
        ws=[w for w in range(W) if (h>>w)&1]
        stats=moments(W,p,q,i,j,d,e)
        n,x,y,xx,yy,xy,bad=map(sum,zip(*(stats[w] for w in ws)))
        u,v,z=n*xx-x*x,n*yy-y*y,n*xy-x*y
        label='F' if u==v==0 else 'A' if z>0 and z*z==u*v else 'D'
        assert row[8:]==[label,label,str(int(not bad))]
        if W==7:
            print('stress',label,n)
            continue
        counts[e,label]+=1
        if not bad and label=='D':
            counts[e,'false']+=1
        if h==2**W-1 and e<p:
            assert label=='D'
        if e==1:
            prev,first=key,label
        else:
            assert key==prev
            gap=min(b-a for a,b in zip(ws,ws[1:]+[ws[0]+W]))
            if gap>=e:
                changes[first,label,e]+=1
expected=sum((2**W-1)*p*q*min(2,p-1)*min(3,p) for W in range(2,7)
             for p in range(2,9) for q in range(p+1,10))
assert len(cases)==expected+1
print(expected,counts,changes)
~~~
