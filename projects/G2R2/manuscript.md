# A sharp interval for first-order sensor lag from ordinal observations on a descending ramp

Mathematical methods draft · 2026-12-28 UTC · No authorship assigned

## Abstract

We ask what a finite set of observations along a descending temperature ramp implies about a first-order time constant when static calibration is an arbitrary nondecreasing function. Each output may be reported as an interval. The unknown transient amplitude can be eliminated by comparing pairs of disjoint output intervals. We prove that the compatible time constants form a single interval, possibly empty or unbounded, and give a crossing-time inversion under strict monotonicity. An exhaustive small-grid calculation matched direct interpolation in 14,580 cases. Simulated triangular sweeps often narrowed the feasible range but failed a predeclared precision target. Even with exact observations on a 65-point grid over one unit of time, the smallest tested ratio of upper to lower bounds was 1.10381, above the target of 1.10.

## 1. Question and scope

Dynamic thermometer calibration often includes a first-order response [1]. A linear dynamic element followed by a static transformation is a Wiener model. Prior work uses output order to fit monotone Wiener models [2] and studies parameter sets under bounded errors or noninvertible readout [3,4]. Our question concerns the geometry of the entire feasible lag set for one affine ramp. No smoothness or gain estimate is imposed on the static function.

Let an input be a−vt, v>0, over the effective observation segment. A state satisfying τX′+X=a−vt has the form X=a−vt+vτ+C exp(−t/τ). A reversal can leave the state below the descending particular solution. Assume C<0 and absorb the offset and positive gain into the readout, giving

$$x(t)=-t-B\exp(-t/\tau),\qquad B>0,\quad \tau>0.$$

The observation times increase strictly. At each time t_i an unknown common nondecreasing function f must satisfy l_i ≤ f(x(t_i)) ≤ u_i. The measured units and error limits remain fixed. The nuisance parameter B is free. In particular we do not force a steady periodic initial state, link the response across different sweeps, or estimate a delay that moves any sample across a ramp corner.

## 2. Sharp feasibility theorem

For every pair i<j with u_i<l_j require B>b_ij(τ). For u_j<l_i require B<b_ij(τ). Here

$$b_{ij}(\tau)=\frac{t_j-t_i}{\exp(-t_i/\tau)-\exp(-t_j/\tau)}.$$

**Theorem.** A positive time constant is feasible exactly when the maximum of all lower bounds (including zero) is below the minimum of all upper bounds (default infinity). The feasible positive time constants form a single open interval, allowing the empty set and infinite endpoints.

**Proof.** Subtracting x(t_i) from x(t_j) gives the required signs whenever observation intervals are strictly separated. Conversely, choose any admissible B and sort the latent values. For each group of equal latent values, assign the maximum lower observation endpoint seen up to and including that group. If this exceeds any upper endpoint in the group, some earlier or tied observation was required by strict interval separation to have a larger latent value. This is impossible. Interpolation of the assigned values extends them to a nondecreasing function. Thus arbitrary-order interval comparisons are sufficient even for clipped readings.

Set z=1/τ and p=τ log(B/τ). For midpoint m and positive half-width d of one time pair, its cutoff in p is m−F(d,z) where

$$F(d,z)=z^{-1}\log\left(\frac{\sinh(dz)}{dz}\right).$$

For two widths d₁>d₂, the difference F(d₁,z)−F(d₂,z) increases strictly in z. Indeed its integral representation in d uses

$$\partial_d F=\coth(dz)-1/(dz),\qquad
\partial_z\partial_d F=d\left((dz)^{-2}-\sinh^{-2}(dz)\right)>0.$$

The inequality follows from sinh(x)>x for x>0. Therefore comparing any lower cutoff in p to any upper cutoff gives a strict one-sided condition on z, or a constant condition when widths are equal. The intersection has no holes. The reciprocal change of variable preserves the interval property. Openness follows from continuity and finitely many strict inequalities. This also gives an endpoint algorithm by bisection of the nonconstant comparisons. Within a common width keep only the largest lower midpoint and smallest upper midpoint. Numerical search limits may truncate the interval, and such imposed boundaries may themselves be feasible.

All time-adjacent comparisons on a regular grid have equal widths. If such comparisons are consistent for one τ, they are consistent for every τ. Peak location alone also imposes no bound on τ when B is free, since any peak p can be set using B=τ exp(p/τ). These results explain the value of comparing readings separated by different intervals.

### Exact equal-output crossings

For strictly increasing f, two exact equal-output pairs require equality within each latent pair. Let outer and inner pairs have half-widths d₁>d₂ and respective midpoints m₁,m₂. Then

$$m_1-m_2=F(d_1,z)-F(d_2,z).$$

The right side increases from zero to d₁−d₂ as z goes from zero to infinity. This follows from the small-argument expansion of sinh and its exponential growth at infinity. There is exactly one finite positive solution when 0<m₁−m₂<d₁−d₂. These conditions concern the crossing geometry alone. The common peak lies strictly inside each pair by strict concavity, so the inner pair must also have a higher output level. Additional readings require their own consistency check. A constant response demonstrates why equality cannot be inferred from ties under mere nondecreasingness.

## 3. Verification design

The [protocol](protocol.md) separated exact enumeration, simulations and crossings. For each of two grids of five timestamps we checked every three-symbol record with symmetric error radii zero and one half. At each of fifteen rational q=exp(−1/τ) values we compared the inequality criterion with direct interpolation over all possible latent orderings. Those orderings were obtained by cutting the B axis at every pair intersection and testing both open cells and their boundary points.

For deterministic numerical examples we imposed a periodic triangular input between 0 and 1 with half-period T equal to 1 or 2. On the descending segment write s=t/T, a=τ/T. Matching the rising and falling solutions periodically gives

$$X=1-s+a-\frac{2a\exp(-s/a)}{1+\exp(-1/a)}.$$

Readings were X+X³, either exact or perturbed by alternating ±0.001 within a known radius of 0.001. A flat response controlled for loss of all order information. We used 8, 16, 32 and 64 equal subintervals and six time constants from 1/16 to 2 by powers of two. Inference retained the free-amplitude model, using the search range [1/64,8]. The two-period analysis intersected the feasible sets with independent nuisance parameters. This relaxation avoids imposing joint calibration. Widths are log₂(upper/lower), in octaves.

## 4. Results

The 972 record and radius combinations generated 14,580 rational checks. All agreed, with 8,190 feasible cases and no missing interior grid value. There were 420 records with no feasible q among the sampled values. Grid emptiness alone cannot prove continuous infeasibility.

All 144 simulated records retained their generating τ. Direct exponential inequalities agreed on 146,967 numerical comparisons outside the registered endpoint tolerance, with 489 points skipped. The [independent review](review.md) checked the intervals by direct feasibility bisection with a known interior point and found maximum endpoint discrepancy about 1.31 × 10⁻¹². The six exact-crossing examples had maximum lag recovery error below 1.4 × 10⁻¹².

![Exact and bounded lag intervals](intervals.svg)

Figure 1. Endpoints clipped to the search range for one 65-reading schedule. All adjacent-only intervals span the full range. A bar reaching the right edge does not imply a finite upper bound outside the search.

Full comparisons narrowed 32 of 48 intervals with exact readings and 32 of 48 with bounded perturbation. Flat responses preserved all nine octaves. The largest single-period gain over adjacent comparisons was 8.858 octaves. With T=1 and 64 subintervals the best exact case, τ=1, had infimum 0.95424 and supremum 1.05330. The resulting ratio 1.10381 **failed the registered below-1.10 criterion**. The corresponding bounded-error interval ran from 0.83687 to 1.20464. For the fastest simulated lag at this schedule the exact ratio exceeded 286.

Joining periods strictly narrowed three of 24 exact cases and three of 24 bounded cases relative to the better individual interval. The largest gains were 0.352 and 0.0503 octave respectively. Thus improvement was possible but uncommon in the grid. These frequencies reflect the chosen parameter enumeration and deterministic perturbation, without sampling uncertainty or population inference.

## 5. Limits and next test

The identified interval is exact for the stated model, including a common nondecreasing readout on a single ramp. It is not a statistical confidence interval. Unknown initial states and readout shape can leave almost every lag admissible. A second thermal pole, input nonlinearity, gain changing during a sweep, clock error or unmodeled hysteresis can invalidate it. No real device, measurement apparatus or commercial advantage has been demonstrated.

A practical next test would compare an independently characterized one-pole reference against a multistage sensor under measured ramp inputs and known error bounds. A useful falsification would be exclusion of the reference lag despite validated assumptions. Prior work on set-membership identification warrants full review before any novelty claim. Possible methods-note venues include *Measurement Science and Technology* and *Systems & Control Letters*. No patent claim is proposed.

## References

1. Yang et al. [First-order compensation for time lag in the dynamic calibration of industrial thermometers](https://doi.org/10.1088/0957-0233/20/1/015109).
2. Pelckmans. [MINLIP for the Identification of Monotone Wiener Systems](https://arxiv.org/abs/1006.4832).
3. Cerone and Regruto. [Set-membership identification of Wiener models with non-invertible nonlinearity](https://doi.org/10.3182/20050703-6-cz-1902.00207).
4. [Parameters set evaluation of Wiener models from data with bounded output errors](https://doi.org/10.1016/S1474-6670(17)34866-8).

[Data and reproduction](README.md) · [Search details](sources.md)
