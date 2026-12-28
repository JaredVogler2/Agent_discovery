# When two missing frequency readings share a neighbor
## Exact mean bias of overlapping Allan variance after linear interpolation

Research note for review • 28 December 2026 • authorship undetermined

### Abstract

Clock records can have the same fraction of missing readings yet respond differently to interpolation. For isolated missing frequency readings in circular white noise, we show that two counts suffice to predict the expected overlapping Allan variance after midpoint filling. The count of gap pairs sharing an observed neighbor enters with a negative coefficient at averaging factor two, vanishes at three and becomes positive thereafter. We derive sharp bounds when gap positions have been lost, give a boundary adjustment for finite records and show why a moving-average noise process requires another pair count. Integer calculations verify the primary prediction for every eligible mask and scale at record lengths 9 through 17. These are model results. Their practical relevance depends on noise and acquisition conditions.

### Motivation and scope

Missing measurements have prompted robust estimators [1], corrections for clock noise classes [2] and alternative imputation procedures [3]. Real fiber links provide one setting where data gaps matter [4]. Our narrower question arises when a record has already been filled by the mean of neighboring frequency measurements. Can one audit its mean bias using only a count of replacements? The proposed answer identifies the extra information lost when timestamps are discarded. We have checked the abstract of [2] but could not compare its full equations. The reduction below may overlap previous work.

### Estimator and result

Condition on a fixed mask of G missing positions among N equally spaced frequency readings with common mean and covariance σ²I, σ² positive. Each missing reading has two available neighbors. Use circular indexing with N greater than 4m and integer m at least two. For each start take the difference of the next two consecutive m-point means. The estimator V is half the average of the squared differences over all starts. The complete expectation is σ²/m. Let P count pairs of missing readings two steps apart, including across the seam. Then the ratio of the filled expectation to the complete expectation is

$$B=1+\frac{(3m-6)G+(m-3)P}{2mN}.$$

To see why, sum covariances at each forward lag over positions, in units of σ². Filling changes the sum of variances by −G/2. The sum at lag one increases by G, since each neighbor enters with weight one half. At lag two the increase is P/4 from shared inputs. More distant lags contribute nothing apart from reverse directions. The unnormalized difference filter has m negative ones followed by m positive ones. Its products summed against shifts zero, one and two give 2m, 2m−3 and 2m−6 by counting opposite signs across the midpoint. Weight the covariance changes by these products, double the nonzero lags and divide by 2mN to obtain B.

Ordinary overlapping windows give the same expression with denominator 2m(N−2m+1) in the additive correction if all gaps have zero-based indices from 2m−1 through N−2m. Every affected filter placement is then present. For other internal positions use the finite sum in [Appendix A](proof.md). Dividing the filled variance by B restores the complete expectation under these assumptions. It need not restore individual realizations or the expected square root.

### How much uncertainty does a count leave?

For G positive, place the gaps in cyclic order. Each spacing is at least two. After reserving two per gap, there are N−2G steps to distribute. P counts spacings receiving none. Consequently P ranges over every integer from max(0,3G−N) to G−1, except that perfect alternation forces P=G. For G=0 take P=0. This constructive argument gives the exact attainable multipliers by substitution. If l and u are their smallest and largest values, division by (l+u)/2 equalizes the two extreme relative mean errors with opposite signs, minimizing their maximum magnitude at (u−l)/(u+l) among positive constant divisors. This criterion ignores sampling variability. See the [extension protocol](extension.md).

### Computational methods

We registered the primary prediction, a comparator omitting the P term, matched masks and sensitivity tests [before calculation](protocol.md). A linear contrast of independent unit innovations has variance equal to the sum of its squared responses to coordinate impulses. We therefore evaluated the statistic on every impulse with amplitude four, retaining integer squared sums. Separate code propagated the covariance matrix through each window. A reviewer received the protocol and raw energies before the team's interpretation and gave an [independent assessment](review.md). All implementations were AI-generated. Exact enumeration supplies no sampling error within each grid. There is no empirical sample or significance testing.

### Results

|m|Mask and length combinations|Maximum absolute error of B|Maximum error omitting P|Cases missed without P|
|---|---:|---:|---:|---:|
|2|9,226|0|1/8|7,203|
|3|8,506|0|0|0|
|4|3,571|0|7/136|2,907|

At N=17 the masks below move the second gap closer while keeping G=2. The figure shows the resulting change in B. Each block represents 1/136.

~~~text
                 lower    0    higher
m = 2                ██   |             −2/136
m = 3                     |              0
m = 4                     |   █         +1/136
~~~

Figure 1. Change from missing positions {0,4} to {0,2}. At m=2 the expected ratio falls from 1 to 67/68. Both masks give 18/17 at m=3. At m=4 the ratio rises from 37/34 to 149/136. [Exact output](results.txt).

Following the primary analysis we registered additional checks on fresh lengths 18 through 21. The attainable energy sets at fixed length, scale and count matched the sharp bounds and intervening values across 188,666 mask-scale cases. The boundary sum passed 5,914 ordinary-window cases with internal gaps, including m=1. [Output](extension.txt).

### Counterexamples and limitations

At N=24 ordinary starts with periodic interpolation violated the circular prediction in 14 of 16 cases, with maximum discrepancy 4/75. Even without periodic interpolation, a single gap at index 2 of an ordinary six-point record at m=2 contributes −1/2 to the unnormalized energy change, giving B=23/24 despite P=0.

For circular readings formed by adding b times the preceding innovation to each independent unit innovation, all 16 cases at each of b=−1/2 and +1/2 violated the white prediction. Maximum errors were 19/66 and 19/234 respectively. The post hoc covariance expansion in [Appendix A](proof.md) introduces pairs at distance three, since two disjoint interpolations can now use correlated neighbors. A separate 252-case two-gap check included that distance. This extension needs further evaluation under longer-range dependence.

Gap selection based on outliers can violate conditional whiteness. Contiguous losses, phase interpolation, drift, irregular sampling and dead time require separate models. Enumeration weights small masks according to their combinatorics and gives no estimate of field prevalence. Real-clock validation should first characterize covariance in complete frequency records, then impose paired masks independently of the readings and compare mean shifts across replicated segments. For priority assessment the first step is an equation-level comparison with [2].

### Reproducibility and declarations

From the repository root run `sh projects/B/reproduce.sh`. [Data dictionary and provenance](../../README.md). No human participants, proprietary data or experimental instruments were used. AI agents developed the proofs, code and text. Human review and attribution remain open. Potential venues for a short methods note are *Metrologia* and *IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control*, subject to prior-art and editorial review.

### References

1. Sesia and Tavella, [robust stability estimation in the presence of missing data](https://doi.org/10.1088/0026-1394/45/6/S19).
2. Galleani and Sesia, [The Corrected Allan Variance](https://doi.org/10.1109/TUFFC.2019.2927424).
3. [Multiple data gaps and stability estimation](https://doi.org/10.1109/TUFFC.2021.3137425).
4. [Frequency transfer over coherent fiber links](https://doi.org/10.1088/1681-7575/ac938e).

[Search methods, access limits and related software](notes.md).
