# A two-lag test for square-root displacement scaling from integer positions

Methods note, 28 December 2026. Authorship and priority remain open.

## Abstract

A movement of a small fraction of a pixel usually leaves the recorded position unchanged. The resulting integer mean-square displacement can grow like the square root of lag even for Brownian motion. For a grid with a uniform independent starting phase we derive an exact comparison of the observed displacement histograms at lags t and k²t for integers k≥2. Unbiased stochastic rounding of the long displacement divided by k must reproduce the short histogram under square-root scaling. Conversely this condition suffices for the two population marginals to have some compatible latent model. For k=2, the correction in the second-moment test is the probability of an odd long displacement. Even perfect agreement can conceal unequal latent diffusivities, as an exact paired example shows. Gaussian quadrature and 1.2 million simulated trajectories illustrate sensitivity to departures from the null, the starting phase and localization error.

## 1. The measurement question

Particle tracking commonly uses the mean-square displacement (MSD) to infer motion [1,2]. Localization errors, subpixel bias [3] and finite resolution can distort that estimate. Anomalous diffusion benchmarks illustrate the difficulty of distinguishing models even with richer trajectory data [4]. We consider the special case in which only hard integer pixel positions survive. We ask whether their distributions at two lags could arise from latent displacements related by a scale factor, without estimating a diffusion coefficient.

Stochastic rounding [5], uniform random grid offsets [6] and the effect of rounding on variance estimators [7] are established ideas. The proposed advance is an observable compatibility criterion for integer displacement histograms, with sharp consequences for apparent diffusivity and a limit on identification from paired data.

## 2. Population criterion

In one dimension, measure distance in pixels. Write Zₛ for the latent displacement from a common reference time and Yₛ=floor(U+Zₛ) for the difference between digitized positions. The starting phase U is uniform on [0,1) and independent of the displacement pair. An independent randomized grid offset before measurement is one way to obtain this condition. For the marginal results uniformity and independence from the displacement at the lag in question suffice. A long time series or a random initial coordinate alone need not guarantee the condition.

Let L=k²t and let p and q be the probability masses of Yₜ and Y_L. The null is Z_L equal in distribution to kZₜ. It includes driftless Brownian motion and static mixtures of diffusivities. It does not require independent jumps, Gaussianity or a Markov model.

For an integer y=kj+r with 0≤r<k, send mass 1−r/k to j and r/k to j+1. Denote this stochastic map by Bₖ. The operation uses Euclidean division also for negative y. In applications one can split histogram weights exactly instead of drawing additional random numbers.

**Proposition 1.** The marginal histograms admit a model satisfying the null if and only if p=Bₖq.

**Proof.** Conditional on a displacement z, floor(U+z) rounds between its two neighboring integers with probabilities preserving its mean. Let J be independent and uniform on {0,…,k−1}. Applying Bₖ to Y_L has the same law as

    floor((floor(U+Z_L)+J)/k) = floor((U+J)/k + Z_L/k).

Since (U+J)/k is uniform on [0,1) and independent of Z_L, the result has mass p under the null. Conversely draw a latent long displacement with the integer law q, set the latent short displacement to that draw divided by k and apply one fresh uniform phase to both. The long observation retains its integer value. The short observation has mass Bₖq. This construction matches just the two marginal laws. It need not match the empirical coupling of the two displacements.

**Distance and scope.** By contraction of total variation under a stochastic map and the triangle inequality, the smallest sum of marginal total variation changes needed to reach compatibility is exactly TV(p,Bₖq). It is attained by changing the short marginal alone. This is a population statement. A plug-in histogram discrepancy has sampling noise.

The integer condition enables a universal mapping. For any noninteger scale c>1 compare a latent long displacement fixed at c with an integer mixture on floor(c), ceil(c) of mean c. Their reported long histograms coincide. Set each latent short displacement equal to its long displacement divided by c. The first reports short displacement 1 surely, whereas the second gives positive probability to 0 and 2. Thus no transformation of the long histogram alone can work for every such scaled pair. These distance and noninteger statements are analytical extensions of the registered forward test.

## 3. Two statistics and a sharp apparent-diffusivity range

For finite second moments put Mₛ=E[Yₛ²] and let r=Y_L mod k. The conditional variance of Bₖ(y) is r(k−r)/k². Consequently under the null

    D = k² Mₜ − M_L − E[r(k−r)] = 0.
    F = Pr(Yₜ=0) − E[(1−|Y_L|/k)₊] = 0.

The second identity uses the weight assigned to zero. At k=2 the moment correction is precisely Pr(Y_L odd). The bounded contrast F also applies without a moment assumption.

Let g(z) be the piecewise linear interpolation of integer squares. Then E[Yₛ² | Zₛ=z]=g(z). Convexity and g(0)=0 imply g(kz)≥kg(z). The correction formula gives M_L≤k²Mₜ. For positive finite moments the ratio of apparent diffusivities satisfies

    1 ≤ [Mₜ/(2t)] / [M_L/(2L)] ≤ k.

The lower bound is attained for nonzero integer latent short displacements with scaled long displacements. The upper bound is attained when |Zₜ|≤1/k almost surely and Pr(Zₜ≠0)>0, since g(z)=|z| there and at the corresponding long displacements. Thus the apparent two-point MSD exponent log(M_L/Mₜ)/log(k²) can range from 1/2 to 1 under square-root scaling. This analytical bound does not require a Gaussian law. For Gaussian motion the endpoints are limiting cases at small and large scales, respectively, by g(z)=|z| near zero and 0≤g(z)−z²≤1/4 everywhere.

For centered Gaussian marginals with SDs σ and σ k^(2H), the transformed long histogram corresponds to rounding a Gaussian of SD σ k^(2H−1). The function g is strictly increasing in magnitude and the conditional probability of zero is (1−|z|)₊. Coupling both scaled variables to the same standard normal shows D>0 and F<0 for H<1/2 and the opposite signs for H>1/2. For the latter function the strict comparison follows from positive normal probability inside both linear regions. Such signs are model-dependent.

## 4. Numerical checks and simulation

The [prospective protocol](protocol.md), commit 76718b6, specified 36 Gaussian cells spanning four short-lag SDs, three integer scale factors and three exponents. Short-lag probabilities used the first moments of truncated normals. Long-lag probabilities used numerical integration against a triangular rounding response. The cutoff included at least twelve SDs plus padding. Across twelve null cells the largest absolute residuals were 2.02×10⁻¹⁵ or less in total variation, 1.14×10⁻¹³ in D and 2.23×10⁻¹⁶ in F. These are numerical checks of an exact result. All 24 alternative cells had the predicted signs.

Ignoring the correction left a maximum absolute moment error of 2.50 pixel². Independent uniform errors on each position would instead subtract (k²−1)/6, leaving a maximum residual of 1.902 pixel². At k=2 and σ=0.25, the apparent diffusivity fell from 0.09974 to 0.05199 pixel² per time unit as lag rose from one to four. The underlying Brownian value was 0.03125 at both lags.

![Null apparent diffusivity and simulated contrasts](figure.svg)

**Figure 1.** Left, the short-to-long apparent diffusivity ratio under Gaussian square-root scaling at k=2. Right, the paired diagnostic for simulated fractional Brownian levels at times one and four. Each point summarizes 200,000 independent tracks.

For the simulation each trajectory had one independent random phase shared across both times. The covariance was σ²(1+4^(2H)−3^(2H))/2. The per-track difference in F lies in [−1,1]. Hoeffding's inequality with a union bound across six cells gives simultaneous 99% intervals of half-width 0.00843 or less. All six covered the computed populations. The two null estimates were 0.00118 and −0.0007625. The subdiffusive estimates were −0.05892 and −0.11828 and the superdiffusive estimates 0.08184 and 0.09909. Both alternatives excluded zero at both SDs. [Independent calculations](review.md) reproduced the reported summaries from the aggregate pairs and checked the population formulas. These intervals assume independence across tracks and do not apply unchanged to overlapping windows of one track.

## 5. Counterexamples and limitations

At σ=0.25 and k=2 the true Brownian null with every start at a pixel center yielded F=+0.11450. Adding independent Gaussian localization errors of SD 0.25 to each frame before digitization under uniform phase instead yielded F=−0.09820. Thus two experimental effects can imitate opposite changes in scaling. The frame-error calculation adds twice the frame variance to each displacement variance, even though a common reference error correlates the two displacements.

Conversely, take a fair sign with long displacement one half pixel in that direction. Model A uses short magnitude 1/4. Model B uses short magnitude 0 or 1/2 with equal probability, independently of phase and sign. Both use the same direction at both lags. Splitting the common phase into quarters gives exactly the same paired reported masses, 1/2 on (0,0) and 1/8 on each of (0,1), (0,−1), (1,1) and (−1,−1). Yet the long-to-short latent MSD ratio is four for A and two for B. Even full knowledge of the observed pair cannot force latent scaling. These examples are constructed processes at the two stated lags. They are not a claim that two Brownian models with distinct diffusivities coincide.

This is a diagnostic of consistency with a measurement model. Real trajectories require checks for spatially varying phase, localization errors, motion blur, drift, finite fields of view and selection. No empirical data were analyzed. The next decisive field test would randomize the grid origin on independent high-resolution tracks, preserve the unrounded displacements as a control and assess sensitivity to exposure and localization noise.

## References

1. X. Michalet. [Mean square displacement analysis of single-particle trajectories with localization error](https://doi.org/10.1103/PhysRevE.82.041914).
2. X. Michalet and A. J. Berglund. [Optimal diffusion coefficient estimation in single-particle tracking](https://doi.org/10.1103/PhysRevE.85.061916).
3. Y. Yifat et al. [Analysis and correction of errors in nanoscale particle tracking using SPIFF](https://arxiv.org/abs/1705.07789v1).
4. [Objective comparison of methods to decode anomalous diffusion](https://doi.org/10.1038/s41467-021-26320-w).
5. M. Croci et al. [Stochastic rounding, implementation, error analysis and applications](https://doi.org/10.1098/rsos.211631).
6. L. Jacques. [A Quantized Johnson–Lindenstrauss Lemma](https://arxiv.org/abs/1309.1507v6).
7. Y. Li and P. A. Mykland. [Rounding Errors and Volatility Estimation](https://doi.org/10.1093/jjfinec/nbu005).

## Editorial and reproducibility notes

See [evidence and code](README.md) and [search history](sources.md). The main originality risk is that the distribution transformation may be viewed as an immediate application of classical dither or nested linear interpolation. A methods note could fit *Physical Review E* or *Measurement Science and Technology* after deeper priority checks and physical validation. No journal or patent submission has been made.
