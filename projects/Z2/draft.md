# When can three passes separate wheel and rail harmonics at the same wavelength?

Research manuscript for review. All measurements here are synthetic. [Complete derivations](proof.md), [design proof](design.md), [replay](README.md) and [independent checks](review.md) form the supplements.

## Abstract

Suppose a wheel harmonic repeats at the spatial wavelength of rail corrugation. Unknown complex response can then confound even repeated measurements. We study two channels with a fixed gain ratio, arbitrary common gain on each pass, and known wheel phases. For three distinct phases per axle, reversing their cyclic order between axles guarantees identification when each wheel component is weaker than the rail component. Preserving order yields an exact disk-contact criterion. At contact the sharp uniform exponents for complex recovery and amplitude recovery are respectively one third and one half. Within counterrotating schedules an equilateral triangle maximizes a worst-case normalized determinant. A simulated amplitude screen returned all 1,024 labels correctly under a prescribed small-slip model with this triangle. Allowing an unmodeled relative gain phase change of up to 0.3 radians led to 149 incorrect calls among 980 issued. Physical use would require a separate check of transfer stability.

## Motivation

An order h polygon on a wheel of radius R repeats every 2πR/h of rolling distance. If this equals the track wavelength, a change in speed scales the temporal frequencies together. Repeated runs still offer phase information. [Sparse angle domain averaging](https://doi.org/10.1016/j.jsv.2026.120148) explicitly addresses wheel detection amid rail corrugation. [Data-driven regression](https://arxiv.org/abs/2604.06620) models coupled axle vibrations and [friction simulations](https://doi.org/10.3390/ma15248765) study simultaneous surface defects. We ask which three pairs of initial phases suffice **for every allowed pair of complex wheel components** when transfer is unknown. This is a constrained [blind calibration](https://doi.org/10.1109/tit.2016.2637933) problem. Generic sample counts need not expose the worst alignments. The closest applied paper was unavailable beyond metadata, leaving priority unresolved [in our search](sources.md).

## Model and analysis

Use two axle signals for one rail, aligned to a common track mark. A complex spatial Fourier coefficient at pass j has the form

$$
 Y_{1j}=s_j q(1+b x_j),\qquad Y_{2j}=s_j(1+d y_j).
$$

The wheel phases x,y are unit complex numbers measured independently of vibration. Wheel phasors b,d are relative to the rail with modulus ≤ρ, where 0<ρ<1. The nonzero pass factor s absorbs rail amplitude and shared transfer. The axle transfer ratio q is nonzero and fixed. This assumes identical response to wheel and rail contributions within a channel and no cross-coupling. Independent gain per channel per pass permits an arbitrary wheel explanation. Absolute wear depth is outside this model.

Pass ratios r=Y₁/Y₂ remove s. Each gives a linear equation with row (1,x,−ry), unknown vector (q,qb,d) and right side r. With two rows a null direction persists about any interior solution. For three distinct phases on each axle, the paired points uniquely define a circle-preserving Möbius map L from x to y. After rotations, preserved cyclic order gives y=(x−a)/(1−ax), a=|L(0)|. Opposite order gives the reciprocal form with 0≤a<1. These refer to phases across passes, regardless of physical rotation direction.

Under preserved order divide r by 1−ax to obtain k(1+bx)/(1+cx), with c=(d−a)/(1−ad), k=q/(1−ad). Three samples identify a fractional linear function by cross multiplication. Its coefficients are unique except when b=c cancels the denominator. The possible c form a disk whose rightmost point is (ρ−a)/(1−aρ). The b disk extends left to −ρ. Thus the function determines both wheels for all admissible triples exactly when

$$
 a\ge a_* = 2ρ/(1+ρ^2).
$$

At equality the disks meet in just one point. Below it, distinct common points give the same reduced constant. For example a=0 and b=d always produces r=q, including zero wheels. For opposite order the reduced denominator is x+c. Its root lies strictly inside the unit disk where the numerator cannot vanish. Recovery is unique.

Let ε be the maximum change in the three ratios divided by the smaller gain modulus |q| across two models. Cross multiplication and quadratic interpolation bound each parameter change times the larger of the two pole-zero gaps |b−c| by O(ε) for the reduced wheels. Separated disks and opposite order give Lipschitz recovery for fixed schedules. At contact, squared distances to the contact point are bounded by a constant times the gap, giving O(ε^{1/3}) complex errors. A [separate follow-up](magnitude-plan.md) uses the linear bound on modulus deficits from the cap to improve amplitude errors to O(√ε). For pairs straddling a fixed threshold τ<ρ the crossed amplitude difference is O(ε/(ρ−τ)). Both global exponents are attained. Near contact, opposite tangential perturbations of size t with inward corrections of order t² give ratio gaps of order t³. Shifting both coefficients along the common normal while preserving their gap of order t gives order t² output gaps with first-order amplitude changes. See the [full proofs and constructions](proof.md).

In the [design follow-up](design-plan.md), impose y=1/x. The determinant magnitude of the three-row system divided by |q| equals the Vandermonde magnitude times |1−bd| divided by the product of |xⱼ+d|. The [maximin value](design.md) is 3√3(1−ρ²)/(1+ρ³), achieved uniquely up to symmetry at equal spacings. This optimizes volume within the stated family. Different losses may select different schedules.

## Simulation

The [primary plan](protocol.md) fixed 512 cases paired across schedules, including 256 deliberately equal complex wheel pairs. Independent amplitudes were drawn uniformly from 0, .1, .2, .45 before imposing equality in the first group. Threshold .15 and cap .5 are dimensionless. Gains have uniform magnitudes .7–1.3 and random phases. We integrated real sinusoids over a symmetric window of 20 wavelengths. Fractional slips were zero or known independent uniform draws within ±.002. For nonzero slip the window produces a sinc attenuation and conjugate leakage. The latter is included in the error budget, along with additive complex noise of magnitude .0005 and encoder errors up to .001 harmonic radians. Each fitted component receives an error disk via the absolute inverse matrix applied to residual bounds [derived here](proof.md). An issued label requires its entire disk to lie on one side of the threshold. A stress test adds independent passwise phase drift to q within ±.3 radians without informing the inversion. No classifier was trained.

## Results

The [complex](boundary.txt) and [amplitude](magnitude.txt) examples at ρ=.5, a=.8 gave successive maximum gap ratios 8.000000 and 3.999982 when t halved to 2⁻¹⁸. The [independent rational check](independent.txt) uses the reduced ratio and matches the cubic exponent. The [determinant audit](design.txt) checked 220 triples at four caps, with only four equally spaced triples tied at each cap among twelve grid points.

![Disk geometry, tangent error families and issued labels](summary.png)

**Figure 1.** Top, possible b and c values at cap .5. Lower left, maximum ratio discrepancy against first-wheel error in each construction on logarithmic axes. Lower right, rates per 1,024 labels. The unfilled portion is abstention. Red counts decisions issued with violated assumptions.

| Phase schedule | Matched calls | Slip calls | Drift calls | Wrong drift calls |
|---|---:|---:|---:|---:|
| Equal phases |482|467|1002|470|
| Counterrotating triangle |1024|1024|980|149|
| Preserved a=.1 |1013|871|989|456|
| Preserved a=.8 |1024|1024|982|262|
| Preserved a=.9 |1024|1024|988|251|
| Independent random phases |1009|1002|964|271|

All in-model calls were correct and no in-model complex enclosure missed. The equal-phase unguarded inverse made 276 matched and 270 slip errors. Counterrotation exceeded 80% coverage and gained 100 percentage points in both equal-wheel comparisons, exceeding the 50-point target. In this finite design the case-level standard errors of these two proportions were zero because each case had the same outcome. No population guarantee follows. Under drift counterrotation called 95.70% (case-level SE .71 percentage points), including errors on 15.2% of calls. [All group counts](scores.csv) and [paired summaries](summary.txt) are available.

## Interpretation

Uniform ambiguity can coexist with many successful fits, as at a=.1. The simulated amplitudes stay below the cap and the random panel misses adversarial boundary pairs. Conversely, the algebraic guarantee at contact permits a singular unrestricted inverse. The sharp examples and random screen test different claims. Equal-wheel enrichment, the known slip and the gap around .15 make these coverage numbers unsuitable as prevalence or reliability estimates. No multiple-testing significance claims are made.

A practical next test would use a controlled rig with an independent surface survey and phase encoders, repeated acquisition at the same mark, and held-out passes to test gain separability. Nearly locked phase evolution could prevent obtaining the desired triples. Real changes in loading, cross-axle coupling and slip estimation can invalidate the bounds. The transfer failure already observed rules out a safety claim. A methods submission to *Mechanical Systems and Signal Processing* or *Journal of Sound and Vibration* would require further priority review and preferably rig evidence.
