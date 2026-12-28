# E1 independent quantitative review • 2026-12-28 UTC

I read the protocol including its correction and raw.csv before the team's analysis or implementation. This is an independent derivation by an AI agent in the same model family. I received the convention for MA noise from the lead. I found no discrepancies in the corrected claims.

## Reasoning

Interpolating phase replaces increments in a block by their average, an orthogonal projection. For a fixed contrast row, its expected squared output under unit white input therefore falls by the squared distance between the row and its blockwise average. The common mean cancels. Within one block that distance is the sum of squared pair differences divided by block size b. A lag d occurs b−d times. Summing the pair differences over starts is the squared distance between a contrast and its d-shift. For 0 < d < b, this equals

    4m − 4 max(m−d,0) + 2 max(m−|m−d|,0)
    = 6d − 8 max(d−m,0) + 2 max(d−2m,0).

There are two overlaps of equal signs and one possible opposite-sign overlap. The other end cannot wrap back into the contrast because 2m+d ≤ N. Summing the second line with weights (b−d)/b yields the protocol formula by summing consecutive integers and squares. This directly explains order invariance and why the original b−1 pivot vanishes. The corrected pivot and mass recovery work in every tested composition and partition. Even a plateau contrast distinguishes two missing phases in one length-three block (loss 8) from two length-two blocks (loss 6).

## Evidence and objections

All 27,717 white rows agree exactly. All 32 sensitivity rows agree by separately evaluating quadratic forms. Bringing the length-two block next to the length-four block changes ordinary loss by −2 at m=6 and circular MA loss by −11/8 at m=2. Knowing just the histogram cannot resolve either case generally.

The independent search first collides at (3,6,6,6,6,6,9,9,9) and (4,4,4,8,8,8,8,8,8). Both have 51 missing phases with losses 117, 222, 363, 423 at the four listed octaves and plateau 423. First minus second is 7/6 at m=3 and −14/3 at m=6. This certificate is independent of the phase-impulse calculation. The CSV contains no N=60 impulse data, so the separate direct-impulse validation was outside this blind check.

An irregular mask is usually observable, making recovery most relevant when only an expected summary survives. Realized contrasts share increments and the inverse involves subtracting nearly equal numbers, followed by a factor b/8. Small measurement errors can thus spoil exact recovery. The collision proves nonidentifiability from the specified expected summaries. It does not establish that the two full sampling distributions coincide or that any particular instrument is biased by this amount. The projection argument itself uses standard linear algebra. Priority of the explicit inverse and collision should be evaluated separately.

## Reproduction

Use Python 3.10 or newer in this directory. Run `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3`.

~~~python
from fractions import Fraction as F
from functools import cache
from collections import Counter,defaultdict
import csv

@cache
def loss(b,m):
    # squared distance between shifted contrasts, lag d
    return sum(F((b-d)*(4*m-4*max(m-d,0)+2*max(0,m-abs(m-d))),b)
               for d in range(1,b))

def seq(n,hi,lo=1,ordered=False):
    if not n:
        yield ()
    for i in range(lo,min(n,hi)+1):
        for tail in seq(n-i,hi,lo if ordered else i,ordered):
            yield (i,)+tail

def sensitive(blocks,m,ma):
    n=sum(blocks)
    def energy(x):
        v=sum(z*z for z in x)
        return F(5,4)*v+sum(u*v for u,v in zip(x,x[1:]+x[:1])) if ma else v
    diff=0
    for i in range(n if ma else n-2*m+1):
        x=[1]*m+[-1]*m+[0]*(n-2*m)
        x=x[-i:]+x[:-i]
        y=[]
        for b in blocks:
            y.extend([F(sum(x[len(y):len(y)+b]),b)]*b)
        diff+=energy(x)-energy(y)
    return diff

data=defaultdict(dict)
for blocks,mode,m,v in list(csv.reader(open("raw.csv")))[1:]:
    b=tuple(map(int,blocks.split()))
    assert int(m) not in data[b,mode]
    data[b,mode][int(m)]=F(v)
for n in [*range(6,14),24]:
    B=n//3
    for blocks in seq(n,B,ordered=n!=24):
        obs=data.pop((blocks,"white"))
        assert obs=={m:sum(loss(b,m) for b in blocks) for m in range(1,B+1)}
        sol=Counter()
        for b in range(B,1,-1):
            r=lambda m:obs[m]-sum(c*loss(k,m) for k,c in sol.items())
            sol[b]=(r(B)-r(b-2))*b/8 if b>=3 else r(B)/3
        sol[1]=n-sum(k*v for k,v in sol.items())
        assert sol==Counter(blocks)
for (blocks,mode),obs in data.items():
    assert obs=={m:sensitive(blocks,m,mode=="ma") for m in range(1,9)}
assert len(data)==4
seen={}
for n in range(2,61):
    for blocks in seq(n,12,2):
        key=(n-len(blocks),)+tuple(sum(loss(b,m) for b in blocks) for m in (1,2,4,8,12))
        if key in seen:
            a=seen[key]
            print(a,blocks,key)
            print([sum(loss(b,m) for b in a)-sum(loss(b,m) for b in blocks) for m in range(1,13)])
            raise SystemExit
        seen[key]=blocks
raise AssertionError
~~~
