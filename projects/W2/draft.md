# Balancing offset laser pulses at a fixed return point to bound thermal diffusivity

Methods draft for critical review. [Proof](proof.md), [protocol](protocol.md), [follow-up](followup.md), [independent review](review.md) and [reproduction files](README.md).

## Abstract

A moving write pulse can leave heat detectable on a later return. We propose changing the delay with a dark turn and comparing powers at transverse offsets proportional to square roots of integers. Equal return readings yield moments of a transformed diffusion width even with unknown monotone sensor response and unknown positive pulse weighting. For exact odd-length moment sequences we derive sharp diffusivity intervals and characterize the effect of gate timing offsets. On 108 synthetic cases the median paired reduction in interval width against separate pitch bounds was 41.16% with ideal readings and 26.39% with 20 binary comparisons per pitch. An unmodeled delay change silently excluded the true value in 105 cases and made three infeasible. The design needs controlled bench validation.

## Background and scope

Thermal history already informs [laser scan compensation](https://doi.org/10.1016/j.mfglet.2020.07.005), [path-level modeling](https://doi.org/10.1016/j.addma.2024.104095) and [melt pool simulation](https://arxiv.org/abs/2308.02473). The latter reports dark overshoots at fixed paths. Its ten validation cases do not provide the matched null measurements required here. [Moving-sample thermography](https://doi.org/10.1016/j.measurement.2018.11.013) already measures diffusivity and [pulse width corrections](https://doi.org/10.1063/1.1136793) are established. We narrow the question to a weak, linear heating regime. Can a return scan constrain diffusion without specifying the distribution of heat weights in the write gate or calibrating the readout curve? We combine offset balances with classical [moment support bounds](https://arxiv.org/abs/1011.0138). The [prior-art screen](sources.md) is limited.

## Protocol and inverse problem

Traverse a finite straight segment at fixed speed with an initial transverse heat profile proportional to exp(−p²/w²). Switch off before changing direction. Change the dark excursion to place the read mark at a chosen delay after outbound closest approach. In separate repeatable trials compare a displaced full pulse at transverse pitch p=d√n with a central write scaled by m. Read at the same point on return under the same conditions. If the return signal is strictly increasing in temperature, equality cancels constant background and unknown emissivity. The power response of the write itself must be linear. Repositioning is dark so extra turn exposure cannot directly mimic a residual.

For each delay T the heat ages lie in [T−h,T+h]. Squared Gaussian width W=B+4αt contains unknown beam width and a common latency through B≥0. Let z=exp(−d²/W). The matched power fractions m₁,m₂,m₃ are expectations of z,z²,z³ with respect to a common normalized positive measure. The measure can differ between delays. This admits unknown heat decay and along-track weighting. A central pulse alone measures total weight and cannot recover spreading without additional assumptions. If the thermal history disappears, changing the write has no observable effect, so no unique balance exists.

For exact moments through odd degree, the extreme generalized eigenvalues of the shifted and unshifted Hankel matrices give the tightest possible support endpoints. Map them back to required squared widths L,U. Each gate imposes

$$
 U-4α(T+h)\le B\le L-4α(T-h).
$$

Eliminating B gives an interval in α≥0. Gaussian quadrature constructs witnesses, making this interval sharp under the arbitrary weighting assumption. Independent timing uncertainty ±∆ widens the two intercept bounds by 4α∆, while the span U−L must still fit 8αh. A constant latency can also confound inference about beam width.

## Fixed synthetic comparison

We integrated a moving Gaussian at delays 200,400,600 µs, half-duration 80 µs, base pitch 60 µm and speed .1,.3,.6 µm/µs. The factorial covered diffusivities 3,5,8 mm²/s, widths 25,50 µm, common lag 0,40 µs and three temporal profiles. At age t=T+u plus lag, the central weight is proportional to (1+s u/h) exp(−(vu)²/W)/(W√t), with s=0 or ±.9. Quadrature at 96 and 192 nodes agreed to 1e−11. We applied a different shifted fourth-power display at each delay and simulated noiseless bisection of the reference fraction. Each comparison assumes reproducibility of the full write/read cycle. The estimator receives the matches and timing windows only.

The one-pitch baseline uses m₁. The separate baseline puts every nth root of m_n within the support interval. The joint estimator uses exact eigenvalue bounds or, after rounding, bounds on weighted means using (z−r)² over a grid of r values. We report paired reductions relative to the separate baseline, with no stochastic population extrapolation.

![Schematic of offset writes, interval widths and timing sensitivity](overview.png)

**Figure 1.** A shows alternate writes, a fixed read mark and alternative dark paths schematically. B gives median interval widths under stable timing. The box search uses outer edges. C shows the exact-match response when the last lag alone increases by 120 µs. The timing-aware result allows independent ±60 µs shifts and a free intercept.

|Comparisons per pitch|One width|Separate width|Joint width|Median paired reduction|
|---|---:|---:|---:|---:|
|12|3.033|3.026|2.981|2.00%|
|16|3.025|3.019|2.702|11.76%|
|20|3.024|3.019|2.232|26.39%|
|Ideal|3.024|3.019|1.698|41.16%|

Widths are medians in mm²/s. Every ordinary interval covered truth and excluded zero. Even one pitch sufficed to exclude zero in this panel. The joint benefit was greater precision. Both primary reduction targets were met. The static control recovered zero. With a hidden +120 µs change, all separate bounds still included truth, whereas the ideal joint estimator failed in every case. Allowing ±60 µs restored coverage because the free intercept absorbs a common 60 µs. Keeping the physical duration constraint made no difference on these panels. In the constructed two-gate control it raised the lower endpoint from 1.4583 to 2.5 mm²/s.

## Follow-up on finite comparisons

For three rounded matches the [exact test](proof.md) checks an individual candidate support in constant arithmetic work. Extremal third moments occur at the lowest feasible second moment with largest compatible mean, and highest second moment with smallest compatible mean. Two-point distributions attain each endpoint. Mixing them covers the intervening range. All 5,120 exact grid checks yielded either explicit witnesses (240) or separating polynomials (4,880).

The first numerical search for projected extrema missed the .002 mm²/s endpoint tolerance on 6, 8 and 17 endpoints across the three budgets. A post hoc priority change favoring broader rectangles gave gaps below .0017 throughout. Independent constructive checks verified all 1,944 gate examples for the inner extrema. Median width improvements over the conservative joint method were 3.72%, 5.85% and below .001%, respectively. The predicted 5% improvement at 12 comparisons **failed** in both searches. The 12-comparison limitation appears largely attributable to the data resolution. Numerical outer edges lack formal rounding certification.

## Limitations and next test

The unknown-weight class permits atoms and arbitrary changes between delays. It excludes evolving pitch-dependent absorption, changes in emissivity between compared trials, material transformations, nonlocal camera integration and temperature-dependent diffusion. A nonlinear detector integrating over time can invalidate pointwise balancing. Repeated bisection also requires fine power control, cooling between trials and a comparator that resolves the final step. The panel does not establish that a scanner can realize the assumed repositioning times. A controlled low-power test on a coupon should first log motion and latency independently, bracket every null, and compare inferred intervals with an independently measured diffusivity. A timing envelope needs external evidence. The synthetic results alone do not justify process control. *Measurement* or *International Journal of Thermal Sciences* could be considered after experimental validation and full-text priority review.
