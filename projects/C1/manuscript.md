# How rounding hides gaps in the Gini coefficients of integer samples

Research note, 28 December 2026. Authorship and priority remain unresolved.

## Abstract

Can an inequality summary inside sharp bounds nevertheless be impossible? Consider N≥3 nonnegative integer observations of known total T>0 under interval constraints on cumulative ordered sums. The uncorrected Gini coefficient has numerator H, the sum of all unordered pairwise absolute differences, and denominator NT. We show that consecutive attainable numerators are at most 2(N−2) apart, except for a possible initial jump from zero to 2(N−1). Both constants are sharp. At half-up reporting resolution 1/q, if NT≥2q(N−2), the reported support follows from the extrema and the initial equality exception. This uniform threshold can fail just one unit of T below it. A generated example with 18 observations has an impossible reported Gini of 0.04 despite attainable values of 0.03 and 0.05 and an unrestricted sample of the same total yielding 0.04.

## 1. Context

Bounds from grouped Lorenz data have a long history [1,2]. A recent implementation for interval releases explicitly allows real incomes and interpolates extremizers [3]. That interpolation may cease to preserve integer unit counts. A count example is the number of items allocated among a fixed set of recipients. Survey weights or currency conversion may make a literal unit model inappropriate for income data.

Brylawski's characterization of the covers of integer partitions in dominance order [4] supplies the transfer mechanism. Kopitzke [5] applies that mechanism to a partition Gini statistic, with the population equal to the total, and derives a generating function. Our objective is to characterize gaps conditional on cumulative interval releases, and to decide when they matter after reporting to finite precision. We make no priority claim for the underlying transfers, rank weights or generating functions.

## 2. Exact gap theorem

Let 0≤x₁≤…≤x_N be integers, Xᵢ their prefix sums, X₀=0 and X_N=T. Allow independent lower and upper bounds on each Xᵢ. Assume at least one feasible profile. Use half-up rounding R_q(y)=floor(qy+1/2), publishing R_q(y)/q. A rounded cumulative share z/q imposes (2z−1)T≤2qXᵢ<(2z+1)T. Its integer endpoints are obtained by ceiling division on the left and subtracting one before floor division on the right. The release and Gini resolutions need not coincide.

Counting appearances of each observation in the pairwise sum gives

    H = Σᵢ (2i−N−1)xᵢ = (N−1)T − 2 Σᵢ₌₁,…,N−1 Xᵢ.

Hence every possible H has the same parity. This necessary condition can leave holes.

**Theorem 1.** Consecutive distinct H values differ by at most 2(N−2) except that, when zero and a positive value both occur, the first gap is exactly from zero to 2(N−1). No unrestricted integer sample of this same N,T fills the latter gap.

**Proof.** The greatest feasible prefix vector U exists. Take the pointwise maximum of all feasible vectors. Each satisfies twice its middle coordinate at most the sum of its neighbors. At each index, use a vector attaining the middle maximum to obtain the same inequality for U. Monotonicity, endpoint values, integrality and the interval conditions are preserved. Its increments therefore form a feasible sorted sample, and the displayed identity makes U the unique minimizer.

Take any other feasible vector X. Select a maximal string of consecutive indices a,…,b at which X is strictly below U. The neighboring coordinates agree, so xₐ is at least one below the corresponding increment of U and x_{b+1} at least one above its corresponding increment. Thus x_{b+1}−xₐ≥2. Among pairs within these positions with difference at least two, choose one of shortest distance i<j. Increase xᵢ by one and decrease xⱼ by one. Adjacent entries remain sorted by separation. For a longer pair shortestness forces xᵢ<x_{i+1} and x_{j−1}<xⱼ. Only Xᵢ through X_{j−1} rise by one, each remaining below or equal to U. This gives a feasible decrease in H of 2(j−i). The nearest smaller value is at least as close.

The only distance above N−2 uses the whole sample. In that case each interior value must lie within one of both extremes by shortestness, so the original sample consists of an integer mean with one unit removed from the first and added to the last. The transfer gives equality. Every unequal integer sample with integer mean has range at least two. The pair of extremes and all pairs joining either extreme to each interior observation already contribute at least 2(N−1). Thus the full jump cannot hide an unrestricted value. If zero and a positive H are both feasible, taking the smallest positive H forces that jump. This proves the theorem.

## 3. Rounding and sharpness

**Corollary.** If NT≥2q(N−2), the reported numerators R_q(H/(NT)) fill the consecutive integer interval between the rounded minimum and maximum whenever the exact minimum is positive. For exact minimum zero and positive maximum, take the union of {0} with the analogous interval starting at H=2(N−1). For a singleton use only its rounded value.

Indeed, outside the exceptional gap a step has scaled length at most one and cannot skip an integer under half-up rounding. Equivalently, under the threshold condition it suffices to ask whether an unrestricted attainable H lies in both the exact constrained range and the proposed rounding bin. The gap at equality is the only possible exclusion and is already absent for unrestricted samples. For N=3 even the exact support inside the constrained range agrees with unrestricted support, by parity and Theorem 1.

**Sharp examples.** Take k=N−1≥3, T=b+ku, b≥1, u≥b+3 and an interval on the first rank whose largest achievable value is b. At x₁=b the contribution of pairs containing it is T−Nb. Taking all other entries equal to u attains that minimum. The next value at x₁=b is 2(k−1) higher, by the integer-mean argument applied to the tail, with one unit transferred between its extremes. Lowering the first rank by at least two raises its contribution by at least 2N. Lowering it by one raises it by N and leaves a nonconstant tail of total ku+1, which adds at least k−1 by any strict split of the ordered tail. Neither case fills the gap. The unrestricted sample

    (b+1, u−2, k−2 copies of u, u+1)

has H exactly 2(k−2) above the minimum, strictly inside the gap. Thus the smaller constant is attained even with an unrestricted witness inside. The larger constant is attained by an unrestricted equal sample and its nearest unequal perturbation.

**Precision boundary, derived after the registered study.** Take N=4, T=12m+1, q=T+1 for any integer m≥1. A share rounded from 1/T at resolution q forces x₁=1 because the bin has width T/q<1 in count units. The construction with b=1 and u=4m gives consecutive numerators T−4 and T. Their report codes are 3m−1 and 3m+1, while the unrestricted numerator T−2 gives code 3m. Thus replacing the sufficient T≥q at N=4 by T≥q−1 fails for infinitely many resolutions. This does not imply necessity for every fixed N or decimal precision.

![Attainable integer Gini numerators in three neighboring bins](figure.svg)

**Figure 1.** Exact supports near 0.04 for N=18 and T=122. The first share rounded to 0.02 admits two integer values, 2 and 3. The constrained H values begin at 68, 100, 102. The bin for 0.04 requires 76.86≤H<98.82. The unrestricted sample (4,5, fifteen copies of 7, 8) yields H=98, highlighted below. It passes the parity, extrema and unrestricted feasibility checks but fails the joint release.

## 4. A constructive support test

Write dᵢ=xᵢ−x_{i−1} with x₀=0. Each dᵢ adds that many columns of height k=N−i+1 to the high end of the sample. Each column costs k units and contributes k(N−k) to H. At a state with k entries unassigned, previous value v and uncommitted mass L, choose d between zero and floor(L/k). Set w=v+d and L′=L−kd. The cumulative total through the current rank is T−L′−(k−1)w. Reject a choice outside the corresponding interval. Otherwise shift the attainable suffix bitset at (k−1,w,L′) left by k(N−k)d and take the bitwise union over choices. The terminal bitset at k=0 contains only zero if L=0 and is empty otherwise. Start at (N,0,T).

Each sorted sample determines exactly one increment path. Reversing the shifts while following set bits constructs a witness. Scanning the bitset within a rounded bin tests the report. The implementation is pseudo-polynomial, with at most (N+1)(T+1)² cached states, O(T+1) transitions per state and bitsets of at most (N−1)T+1 bits. The recursion depth is linear in N. This is a reference calculation for modest totals.

## 5. Finite verification and limitations

The [primary protocol](protocol.md) preceded testing. The direct partition enumeration for N=3…8 and T=1…24 used 16,402 samples, no release or single-rank or all-interior-rank releases at tenths and hundredths. The 29,836 nonempty classes yielded 97,702 class-specific numerator witnesses. Exact supports and reconstructed witnesses agreed throughout. Both sharp constants were attained for every N=4…8. Comparing the unrestricted-in-range rule with exact bin feasibility produced 32 false class/bin pairs at tenths in 32 classes, and 4,482 at hundredths in 2,350 classes. All 24,639 tenths classes meeting the threshold passed. No hundredth classes in this small grid met it.

The separate construction scan retained 3,994 family rows. Positive released shares admitting multiple first values gave 6 failures at hundredth share precision and 31 at tenth share precision, using hundredths for Gini throughout. These counts concern the specified witness only. Independent [review](review.md) checked the small classes and family. A [further registered calculation](boxes-protocol.md) at T=25…28 and N=3…8 inspected 6,541,924 potentially violating pairs among 8,280,362 unequal-numerator pairs. The tight coordinatewise box containing two prefix vectors is contained in every admissible box retaining both. Finding another sample of intermediate H inside this tight box rules out consecutiveness in all such boxes. No violations occurred.

These are exact properties and deterministic checks. Frequencies count release designs, with samples reused across designs. They have no population or error-rate interpretation. Data-dependent rounding, noncumulative subgroup constraints, negative incomes, varying totals, unequal weights and alternative Gini normalization change the problem. The example makes no claim about a particular published statistical agency table. A practical follow-up is to identify an administrative release with genuinely indivisible units and an independently verified rounding policy.

## References and status

1. J. L. Gastwirth. [The estimation of the Lorenz curve and Gini index](https://doi.org/10.2307/1937992).
2. P. Shi and A. R. Zhang. [Calculating the upper bound of the Gini coefficient using grouped data and a case study of China](https://doi.org/10.1007/s11425-023-2375-y).
3. [Lorenz Range, methods report at a411642](https://github.com/loaff123/lorenz-range/blob/a411642fb33e6ac4715e8876e78dcf0ac1a64316/REPORT.md).
4. T. Brylawski. [The lattice of integer partitions](https://doi.org/10.1016/0012-365X%2873%2990094-0).
5. G. Kopitzke. [The Gini Index of an Integer Partition](https://arxiv.org/abs/2005.04284v2), §§4 and 5.2.

A short note could fit *Discrete Mathematics* or *Journal of Integer Sequences* if additional review supports originality. The chief risk is that a reader may regard these gap and reporting consequences as direct corollaries of classical partition covers. See [search history](sources.md) and [reproduction guide](README.md). No submission or patent action has occurred.
