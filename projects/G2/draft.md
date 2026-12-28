# When can a longer exposure create a transit-period alias?

*Technical note for review. Authorship and priority undetermined.*

## Abstract

Given two box transits and a repeating list of exposure starts, we ask whether the observed light curves coincide after separate fits of depth and constant baseline. A nonflat alias requires equal orbital periods after each is divided by its greatest common divisor with the observing cycle. A residue test characterizes both flat and nonflat aliases. Increasing exposure duration by one tick can either create or resolve an alias, even with disjoint exposures and arbitrarily small transit duty cycle. Exhaustive comparison against direct integration agreed in 549,780 specified grid cases. These are structural statements about exact periodic data.

## Motivation

Two nonconsecutive transits can leave several admissible periods [1,2]. Finite integration distorts the apparent shape [3], and visibility enters transit yield calculations [4]. A complementary design question is whether *any number* of repeats of a fixed schedule can distinguish two proposed ephemerides. An answer can reveal when a follow-up plan needs a new observing offset. Our idealized model isolates the role of integration from fitting uncertainty.

## Model and criterion

Time is measured in ticks. The first trial predicts an in-transit indicator when $(t-i)\bmod p<d$. For the second replace $(p,i)$ by $(q,j)$, with $1\le d<p<q$. Let $x(t),y(t)$ count in-transit ticks among $t,\ldots,t+e-1$, with $1\le e\le p$. Starts are $t=w+nW$, where $w$ ranges over a fixed nonempty subset of $0,\ldots,W-1$ and $n\ge0$. Counts differ from integrated fractional depths by a fixed scale. Fitting separate flux models with unrestricted constant baselines and strictly positive depths permits equality exactly if $y=ax+b$ on all starts, for one $a>0$ and real $b$. Two constant series give a flat alias. One constant and one varying series are distinct.

Put $P=p/\gcd(p,W)$, $Q=q/\gcd(q,W)$ and $c=\gcd(P,Q)$. For a given $w$ the first sequence repeats every $P$ cycles and the second every $Q$. These need not be their least periods.

**Theorem 1.** For each $w$ and $0\le k<c$, collect separately the first values for $0\le n<P$, $n\equiv k\pmod c$, and second values for $0\le n<Q$ with the same congruence. Equivalence holds exactly when both sets are singletons in every group and the resulting pairs all lie on a common straight line of finite positive slope.

*Proof.* Two cycle indices modulo $P$ and $Q$ are simultaneously attainable precisely when equal modulo $c$, by the generalized Chinese remainder theorem. Every group is therefore the Cartesian product of the two value sets. A finite positive slope allows no horizontal or vertical pair of distinct points. Conversely the common line maps every observed pair as required. A full scan indexes $P+Q$ individual values per offset, versus $\operatorname{lcm}(P,Q)$ pairs for a direct joint-period scan. This comparison counts indexed values before early termination. The [finite horizon comparison](horizon.md) below applies a classical agreement theorem and gives a competitive alternative of the same linear order.

**Theorem 2 (box-specific, derived after registration).** A nonconstant alias implies $P=Q$.

*Proof.* For a trial of period $p$, center the exposure relative to the transit. Let $r\in[0,p/2]$ be circular distance between the midpoints of their continuous intervals of lengths $e,d$. The integrated count equals the overlap length because all boundaries are integral. For $d+e\le p$ the overlap is $\max(0,\min(d,e,(d+e)/2-r))$. For $d+e>p$, use the overlap of the two complementary arcs plus $d+e-p$. Both midpoints shift by half a period, leaving $r$ unchanged. For $e=p$ the count is simply $d$. Thus in all cases overlap is a common nondecreasing function $f$ of $\cos(2\pi r/p)$.

If $P>c$, any first-template group visits the vertices of a regular $P/c$-gon of relative midpoint phases, since stepping by $cW$ modulo $p$ has order $P/c$. Their cosines have mean zero by summing roots of unity. Hence their minimum and maximum bracket zero. Constancy of the overlap at these vertices forces it to equal $f(0)$ by monotonicity, independently of $w,k$. The first record is then flat and so is its positive affine image. The second template gives the same conclusion when $Q>c$. A nonflat alias consequently requires $P=Q=c$. The argument works even if each trial has a different fixed duration satisfying its own box constraints.

Equality of reduced periods alone is insufficient. For $W=2$, start 0, $p=3,q=6,i=j=0,d=1,e=2$, the records over three cycles are $(1,1,0)$ and $(1,0,0)$. Equal first values would require equal second values. For full coverage $W$ can equivalently be set to one. The second record varies because $d,e<q$, so distinct periods cannot alias.

## Exposure reversals

For any $p\ge5$, set $q=p+1$, $W=pq$, $i=j=0$ and $d=1$. Observe at starts $0,2,p-1$ each cycle. At $e=1$ both records equal $(1,0,0)$. At $e=2$ the last exposure now reaches the shorter period's next transit only. The pair becomes distinguishable. Instead observe at $0,2,p$. At $e=1$ the first record is $(1,0,1)$ and the second $(1,0,0)$. At $e=2$ both equal $(1,0,1)$. These post-grid constructions retain three disjoint exposures and arbitrary small transit fraction, at the cost of sparse sampling and a long observing cycle. The common phase convention holds exposure starts fixed, not their centers.

![Two schedules for periods 10 and 11](figure.svg)

## Prospective checks and results

The [protocol](protocol.md) fixed a finite grid, two competing tests and exact failure criteria. We integrated by counting ticks through a joint period and independently used cyclic interval intersections within the grouped algorithm. Direct comparisons use the slope through the first two distinct observed values. Grouped comparisons use lexicographic extremes. Both use integer cross-products. An [independent review](review.md) used centered moments.

|Exposure|Distinct|Both flat|Nonconstant alias|
|---:|---:|---:|---:|
|1|182,612|3,722|258|
|2|184,970|1,460|162|
|3|175,493|1,103|0|

There were zero disagreements and zero failures among 21,510 full-mask controls with $e<p$. The group-constancy condition alone admitted 11,733 false positives. Extending from one to two ticks resolved 170 nonconstant aliases into distinguishable pairs and created 72 from distinguishable pairs. The counts were 54 and 48 on nonoverlapping schedules. At three ticks, where the grid excludes $p=2$, 156 nonconstant aliases at one tick became distinguishable and none formed from distinct pairs. Including both extensions gives 66 resolutions and 48 creations with disjoint exposures. No nonconstant alias had unequal reduced periods. In the registered stress example the unshortened grouped scan spans 4,044 individual values against 2,044,234 joint observations. Both reject equivalence. No timing advantage is inferred.

## How many schedule repeats suffice?

The [Fine–Wilf theorem](https://doi.org/10.1090/S0002-9939-1965-0174934-9) gives a sharper baseline than a joint period. A single positive affine transformation matching the first P+Q−c cycles matches forever. At each offset its two sequences agree over this many entries, sufficient to force common period c on the shared prefix. The prefix contains complete periods of both, so it determines all later values. In the stress example this requires at most 4,042 observed pairs. The grouped computation visits 4,044 individual values. Counting these different units cannot establish a speed advantage.

A [separately registered test](horizon-protocol.md) matched the horizon against both algorithms in all 738,080 additional cases. In 1,139 cases a nonconstant alias still present one cycle earlier was resolved at the bound. [Proof, exact examples and results](horizon.md) show worst-case sharpness even for arbitrarily sparse unit-duration events.

## Limitations and next test

An alias for a specific pair is sufficient to disprove uniqueness. Rejection of that pair leaves other phases, durations and periods open. Counts depend strongly on grid multiplicities and are not occurrence frequencies. There is no sampling uncertainty in the enumerated counts. Exact distinction does not supply a lower bound on signal-to-noise ratio or warrant an observing recommendation. Real exposures can have irregular times, limited mission length, changing duration, non-box shapes and correlated noise. A useful validation would perturb actual TESS timestamps and bound the residual separation after fitting uncertain transit phases and shapes. Priority is open, especially in periodic sampling theory. Potential venues after broader validation include *Research Notes of the AAS* for a short result and *PASP* for a methods study.

## References

1. [Cooke et al., Resolving period aliases for TESS monotransits recovered during the extended mission](https://arxiv.org/abs/2011.05832).
2. [Osborn et al., Uncovering the true periods of the young sub-Neptunes orbiting TOI-2076](https://arxiv.org/abs/2203.03194).
3. [Kipping, Binning is sinning](https://arxiv.org/abs/1004.3741).
4. [Beatty and Gaudi, Predicting the yields of photometric surveys for transiting extrasolar planets](https://arxiv.org/abs/0804.1150).

See [search record](sources.md) for comparisons and access limits.
