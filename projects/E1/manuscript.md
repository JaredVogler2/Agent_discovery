# Which phase gaps survive averaging across scales?

**Identifying interpolation block lengths from expected overlapping Allan variance**
Research note • 28 December 2026 • authorship open

## Abstract

Linear interpolation between retained clock phases replaces each intervening frequency increment by the block mean. For white frequency noise this reduces expected squared contrast energy. We show how to reconstruct the block-length histogram from exact losses at successive integer averaging factors. We give two different partitions of 60 increments that have equal missing counts and equal expected losses at factors 1, 2, 4 and 8 and at saturation. Factor 3 separates them. A bounded-error calculation shows why the exact inverse does not by itself provide a practical estimator for a single instrument record.

## Background

Missing clock data and bias correction have an established literature [1,2]. Allan variance also has a wavelet interpretation [3]. Interpolation has been compared with missing-data methods in wavelet variance analysis [4], and expected variance functions have been used for parameter fitting [5]. We ask what information about the missing phase pattern survives in the expected loss curve. A possible application is auditing summary-only simulation archives where the mask was discarded. If the original mask is available its histogram can simply be counted.

Unlike [our earlier frequency-fill study](../B/manuscript.md), the operation here preserves the sum of increments across each gap. This changes even the possible sign of bias. At averaging factor four a single interpolated frequency in the earlier circular white model increases expected variance. A single missing phase here decreases it.

## Model

Observe phases at selected integer endpoints from 0 to N, retaining both ends. The step lengths between consecutive observations form a partition in time order. Length b spans b−1 missing phases. Assume frequency increments have common mean and identity covariance conditional on this partition. For other known common variances divide the loss by that variance first.

Use N circular starts on the increments, extending phase by the total change after one revolution. At each start contrast the sums of two consecutive groups of m increments. Define L(m) as the expected complete sum of squared contrasts minus its interpolated counterpart. Complete energy is 2mN. Expected overlapping Allan variance after filling is therefore

**1/m − L(m)/(2m²N).**

Fix a known integer bound B≥2 on all block lengths, with N≥3B and 1≤m≤B. This sufficient size condition avoids wraparound terms within a block.

## Exact transform

Define S(t)=(t³−t)/6 for positive integer t, zero otherwise. Each block of length b contributes

**K(b,m) = b²−1 − 8 S(b−m)/b + 2 S(b−2m)/b.**

Sum K over blocks to obtain L. In particular, order is lost. Every contribution is nonnegative.

**Proof.** Interpolation replaces the increments within each block by their average, a symmetric orthogonal projection. White covariance converts expected squared contrast into squared coefficient norm, since the constant mean cancels. Loss is the squared distance of each contrast row from its projection. Within one block that distance is the sum of squared pairwise coefficient differences divided by b. For distance d there are b−d pairs. Over all starts, the squared distance between a contrast and its d-step shift is

**6d − 8(d−m)₊ + 2(d−2m)₊,**

where positive part truncates below zero. Indeed the two rows of m negative and m positive units have inner product 2(m−d)₊ − (m−|m−d|)₊ by counting overlaps. The opposite circular direction adds no overlap since 2m+d≤N. Subtracting twice that product from 4m gives the displayed expression. Multiplication by (b−d)/b and summation over d=1,…,b−1 gives K since the sum of (t−j)j over 1≤j<t is S(t). This also proves nonnegativity independently of cancellation in the polynomial.

## Inverse and error tolerance

The loss plateaus at or before B−1. Start with residual curve y=L. For b=B down through 3 compute

**count(b) = b [y(B)−y(b−2)] / 8.**

Subtract count(b) times the entire K(b,·) curve before proceeding. Smaller blocks have already plateaued at b−2 and the length-b deficit is 8/b because S(2)=1. Recover count(2) from the remaining plateau divided by 3, then count(1) from the remaining mass N. Thus scale B can be replaced by B−1. An initial indexing error used b−1 in the difference. S(1)=0 makes that pivot vanish. The correction was [committed before computation](protocol.md).

For errors of magnitude at most ε in each L, round each count to the nearest integer before subtraction. Conditional on correct previous steps the two errors can differ by 2ε, so count error before rounding is at most bε/4. Thus ε<2/B suffices by induction. The residual length-two error is at most ε/3. This is a deterministic guarantee in unnormalized energy units. Conversion from Allan variance magnifies absolute errors by 2m²N.

## Experiments and results

We evaluated each coordinate impulse by accumulating increments into phase, filling the interior linearly and taking phase second differences. Summing squared responses gives exact expected energy by identity covariance. Integer amplitude scaling cleared denominators. Separate code projected contrast coefficients directly. An independent AI [review](review.md) used pairwise distances and repeated the collision search. No time series were sampled.

All admissible ordered compositions for N=6 through 13 with B=floor(N/3), plus sorted partitions at N=24 with B=8, yielded 6,276 configurations. Across 27,717 scale evaluations the maximum absolute formula error was zero. All histograms were recovered. At N=9 and m=3, two missing phases in one length-three block give loss 8. Two length-two blocks give 6. A count alone cannot predict loss.

### Figure 1. Two patterns indistinguishable at the tested octaves

~~~text
A   3 | 6 | 6 | 6 | 6 | 6 | 9 | 9 | 9
B   4 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8
~~~

Each entry gives a step length. Both patterns omit 51 interior phases.

|Factor m|1|2|3|4|5|6|7|8–12|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|A loss|117|222|917/3|363|1189/3|1237/3|1261/3|423|
|B loss|117|222|609/2|363|399|417|423|423|
|A minus B|0|0|7/6|0|−8/3|−14/3|−8/3|0|

The first match in the [registered search order](protocol.md) occurred at candidate 338,997. Both direct impulses and coefficient projection verified it. It establishes ambiguity for those summaries, without implying equality of sampling distributions or minimal example size. In an ordinary record padding each end with 23 singleton increments preserves the displayed losses because every contrast touching a nonsingleton block is fully included at m≤12. [Exact results](results.txt).

### Sensitivity and limitations

For B=12 the rounding guarantee is ε<1/6. An exploratory radius 0.33 failed because opposing errors add. At 0.16, all 4,096 sign corners per pattern passed. Adding 0.17 at scale 12 and subtracting it at scale 10 yields a spurious length-12 count in both patterns. This is a failure of the greedy decoder. A feasibility check could reject the resulting histogram. [Post hoc tests](sensitivity.py).

In 32 registered sensitivity rows, moving a length-two block from beside a length-four block to six singleton steps away changed the loss. At N=24 the adjacent arrangement gave 2 less loss at m=6 with ordinary windows and 11/8 less at m=2 with circular moving-average noise of coefficient 1/2. Projection and direct calculations agreed exactly. Boundaries and dependence can therefore invalidate histogram sufficiency.

No empirical precision, sampling confidence or population frequency follows from the grid. A real test would require repeated independent records with the same mask and calibrated covariance. Compare between-mask expected differences with uncertainty across records before using inversion for diagnosis. Phase drift, unknown noise scale, informative missingness and sparse scale grids remain obstacles.

## References and declarations

1. Galleani and Sesia, [The Corrected Allan Variance](https://doi.org/10.1109/TUFFC.2019.2927424).
2. [Multiple data gaps in frequency stability analysis](https://doi.org/10.1109/TUFFC.2021.3137425).
3. [The relation of the Allan- and Delta-variance to the continuous wavelet transform](https://arxiv.org/abs/astro-ph/9904190).
4. Craigmile and Mondal, [Estimation of long-range dependence in gappy Gaussian time series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7394483/).
5. [Wavelet-based moment matching](https://arxiv.org/abs/1911.07049).

[Clock search](notes.md) and [adjacent literature](adjacent.md). Priority remains open, including equation-level comparison with [1]. AI agents performed the analysis and drafted this note. Possible venues after human review include *Metrologia* and *IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control*. Reproduce with `sh projects/E1/reproduce.sh` from the repository root. [Data and software](../../cycle2.md).
