# What can rounded sound levels establish about concentrated energy?

**Methods note for review · Candidate venue: Applied Acoustics**

## Abstract

A short table of equivalent and exceedance sound levels cannot identify a source. It can sometimes establish how much energy lies above a relative threshold. We derive sharp bounds by projecting a sorted finite sample onto its mean scale, number of high bins and high-bin energy. Under a hypothetical background ceiling equal to the mean, 196 of 15,735 sampled Dublin five-minute records force a majority of all energy to come from other contributions in high bins, conditional on a one-second rank convention. High L10 alone supplies the key inequality for 193 of those 196. Thirteen records contradict the model itself. In 3,826 longer windows with observable bins, summaries rounded to tenths certified only 20 of 239 analogous majorities, with no false calls. A failure to certify gives little reassurance. No positive lower bound on a distinct source follows without an external restriction.

## Question and design

[Intermittency ratio](https://doi.org/10.1038/jes.2015.56) describes concentrated acoustic energy. Applications include [road traffic site classification](https://doi.org/10.3390/s19235136) and [sound-event detection](https://doi.org/10.1515/noise-2024-0014). We ask the inverse question for a specified bin-based version. Given only rounded levels, which shares remain compatible? Temporal order, event runs and sound labels are lost. We do not reconstruct an event detector.

We used Dublin City Council's [Ambient Sound Monitoring Network](https://data.smartdublin.ie/dataset/ambient-sound-monitoring-network), calendar 2015. The [protocol](protocol.md) preceded scoring. Of 14 ZIP links, 11 yielded readable archives and three contained identical error pages even on retry. Of 1,139,672 non-comment nonempty lines, 287 had unparsed times, 5,784 failed date filtering including the two clock-change dates, 2,929 were off-grid, 1,544 belonged to duplicate timestamps and 157 more lacked usable triplets. We retained 1,128,971 records. See [attribution, recovery and literature search](sources.md).

We sampled 00:05, 06:05, 12:05 and 18:05 by printed local labels. The nominal interpretation is 300 equal one-second bins, A-weighted Leq as energy mean, L10 and L95 as descending ranks 30 and 285, support 20–130 dB, all three readings rounded within ±0.005 dB. Meter firmware, time weighting and actual sample count remain unknown. The test prespecified at least ten sites with 500 compatible samples each and predicted at least five sites with five distinct dates forcing a capped majority. Computed lower bounds must exceed 0.5000001. These are deterministic sample counts with repeated dates and sites. No independence or population sampling claim is used.

## Derivation

Write the positive energies in descending order as xᵢ. Put μ equal to their arithmetic mean, λ = 10^0.3, yᵢ = xᵢ/μ. Then Σyᵢ = N. Count m bins strictly above λ and write H for their normalized sum. The share is H/N. For nonnegative additive background and residual energy with background at most βμ per bin, 0 ≤ β < λ, the sharp minimum residual contribution in high bins for that vector is (H−βm)/N. Saturating the cap there attains it. With no cap, all energy could be background. L95 does not imply a ceiling. Phase interactions or changing populations of sound sources can invalidate the additive interpretation.

Let q be the energy corresponding to printed Leq. Set z = q/μ, bounded by 10^(±δ/10) for half-cell δ dB. Express the support and percentile cells as energy ratios to q. For each i, take Aᵢ as the maximum of the floor and all lower limits at ranks k ≥ i, and Bᵢ as the minimum of the ceiling and all upper limits at ranks k ≤ i. Both sequences decrease weakly. Aᵢ > Bᵢ is impossible. Otherwise yᵢ lies between Aᵢz and Bᵢz. This encoding plus sorting is equivalent to the original rank conditions.

Enumerate integers m ≥ 0 with mλ < N. Require Bₘz > λ when m > 0 and Aₘ₊₁z ≤ λ. For a fixed z and m the constraints on H reduce to

    F = Σ(i≤m) max(Aᵢz,λ)
    G = N − Σ(i>m) min(Bᵢz,λ)
    U = min(Σ(i≤m) Bᵢz, N − Σ(i>m) Aᵢz)
    max(F,G) ≤ H ≤ U.

The F inequality is strict if any high lower endpoint is at or below λ. Necessity follows by summing the coordinate bounds. For sufficiency interpolate separately between the ordered lower and upper vectors in each block to reach sums H and N−H. Both endpoint vectors are monotone. Where a lower endpoint equals λ in the high block the strict sum condition guarantees a positive interpolation weight toward the upper vector, whose entries all exceed λ. Constant blocks require no interpolation. Thus ordering across and within blocks holds.

F is the maximum over r = 0,…,m of z times the sum of the first r lower ratios plus (m−r)λ. Require strict inequality against each r < m. G is the maximum over s = m,…,N of N−(s−m)λ minus z times the sum of B after s. Only endpoints and block boundaries matter because the expressions vary linearly inside constant blocks. For a final constant block of A ending at m, equality with its strict interior forms would also give equality at its strict left endpoint.

Compare every lower line to both upper lines, retaining strictness. This leaves an interval in z, possibly empty or a closed singleton. For a nonempty set the closure gives sharp infimum and supremum, since interpolating toward any feasible point approaches excluded boundaries. The lower envelope of admissible H is a maximum of increasing, decreasing and constant lines, minimized at a scale endpoint or an increasing/decreasing intersection, including the case of a flat minimum. The upper envelope peaks at the crossing of the two upper lines clipped to the scale interval. Optimize separately for every m before subtracting βm and combining. This avoids substituting a rounded mean into a strict threshold. With a fixed number of reported percentiles, prefix and suffix sums and a constant number of line comparisons per count give linear work in N.

## Results

All eleven readable sites passed the sample-size requirement. Eight had five or more distinct positive dates, also when requiring simultaneous success of all five models on the same records. Exactly 195 nominal calls survived this intersection. We conservatively treated any incompatible model as failure of joint certification. The count of capped majorities ranged from one at Chapelizod Road to 68 at Raheny. The 13 nominal incompatibilities all have minimum possible energy exceeding the allowed total. In 11, the first 30 ranks alone exceed it. This is evidence against applying the convention universally. Instrument settings, percentile interpolation or differences between the series used to compute levels could matter more than rounding.

| Five-minute model | Incompatible | High share forced above half | Capped majority β = 1 | High share below half guaranteed | Mean interval width |
|---|---:|---:|---:|---:|---:|
| Nominal | 13 | 568 | 196 | 1,570 | .576 |
| Ranks 31 and 286 | 14 | 672 | 227 | 1,570 | .570 |
| 3,000 bins | 13 | 568 | 196 | 1,494 | .578 |
| 0–160 dB support | 13 | 568 | 196 | 1,566 | .576 |
| Drop L95 | 11 | 570 | 198 | 0 | .817 |

Each row uses the same 15,735 samples. Widths exclude incompatibilities. The upper-bound decision uses <0.4999999. Nominal β = 0.5 and 1.5 gave 332 and 99 calls respectively. Dropping L95 admits cases previously incompatible, explaining the apparent gain. See [site counts](within_counts.csv).

**Why the calls occur.** If a is the lowest L10 energy divided by the highest possible mean and a > 6.000001, the top tenth alone guarantees a residual share at least (a−1)/10. This explains 193 nominal positives. Only three use the opposite mechanism. Low L10 leaves insufficient capacity below the threshold to explain the mean. For example at Dolphins Barn on 12 November, 00:05, Leq 63.90, L10 56.24 and L95 45.12 dB force a capped share of at least 0.6637. The [independent review](review.md) supplies witnesses for both mechanisms. Its [initial shortcut](audit-plan.md) recovered only three and missed the site gate. I learned those candidate counts after implementing the general solver and before scoring. The complementary high-L10 check followed the general result. The witnesses verify positives, with no independent general proof of all negative decisions.

![Five-minute positive counts and observed-bin validation](figure.png)

*Figure 1. A shows positive counts by site and mechanism. B compares cap-subtracted energy from known bins with lower bounds from rounded Leq, L10 and L95. Dashed lines mark one half. Points below the horizontal line and right of the vertical line show missed majorities.*

## Known-bin validation and its limits

The registered complete-day test had **zero** qualifying days. Of 3,956 represented site-days, 3,785 had 287 labels. The [secondary protocol](day-plan.md) preceded calculation of window energies. It required all 286 labels from 00:05 to 23:50, leaving 3,826 windows after excluding 130 incomplete interiors. We treated printed five-minute Leq as exact equal-bin levels, computed the mean in energy, used descending ranks ceil(pN/100), then rounded the new summaries with ties away from zero. The exact-bin reference gives 486 high-share majorities and 239 cap-subtracted majorities.

| Constructed summaries | High majorities certified | Capped majorities certified | High majority excluded | Mean interval width |
|---|---:|---:|---:|---:|
| Tenths, L10 and L95 | 22 | 20 | 1 | .831 |
| Whole dB, same ranks | 16 | 16 | 0 | .914 |
| Tenths, add L1 and L50 | 37 | 34 | 289 | .580 |

No share escaped the calculated bounds at tolerance 10⁻⁸ and no false positive occurred. The expected containment checks implementation. Even with extra ranks 205 of 239 capped majorities remained uncertified. These windows reuse the archive and test information loss on a different timescale. They cannot verify within-period ranks, physical background or source identities.

## Implications

Use a majority certificate only with separately justified rank, averaging and background assumptions. In this archive most successes can be screened by the elementary high-L10 inequality, subject to a feasibility check. The general method also bounds unresolved cases and can exclude majorities. A useful next test would compare synchronized native-rate energies with externally documented summary settings and an independently bounded background. Until then, these results support conditional energy statements alone.
