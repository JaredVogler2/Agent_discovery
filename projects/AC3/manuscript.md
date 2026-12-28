# When does staggering rowing strokes reduce hull work at fixed speed?

*Theory and numerical experiments · 28 December 2026 · draft for technical review*

## Abstract

Can minimizing shell speed variance cost extra drag work? In 135 synthetic two-rower comparisons both objectives chose a half-cycle delay, contradicting our primary prediction. Minimizing acceleration variance gave a different answer in 26 cases. For a periodic quadratic-resistance model we prove that every mixture of stroke delays reduces or preserves the thrust required at fixed mean speed and hence the shell speed variance. The same ceiling holds for drag work under either of two sufficient conditions, one using only synchronous motion. This ordering relative to synchronization does not identify the best staggered timing. A separately registered perturbation construction gives unequal optimal delays, with an excess in normalized drag power of order four in motion amplitude. No measured rowing performance is inferred.

## Motivation

Coupled ergometer experiments link antiphase rowing with [improved velocity efficiency](https://doi.org/10.1371/journal.pone.0054996). On water, [Cuijpers et al.](https://doi.org/10.3389/fspor.2026.1604958) found reduced surge fluctuations in a steady subset of pairs without faster race times. The [drag cost of velocity fluctuations](https://doi.org/10.1016/j.proeng.2016.06.299) motivates a narrower question. Holding mean speed fixed, does a pattern with least variance minimize work dissipated against hull drag? The third central moment matters even if the resistance law is exactly quadratic. We separate a comparison against synchronization from optimization among staggered schedules. [Prior work and search limitations](sources.md) include technical aspects of blade efficiency omitted here.

## Periodic model

Let ⟨·⟩ denote a cycle average. U>0 is prescribed mean speed, B the period in seconds, M total mass, μ the moving mass fraction and K>0 the quadratic drag constant. Let f(t)≥0 have mean one and x(t) be forward center-of-mass displacement relative to the shell for that moving mass. For a distribution of delays denote translated averages by bars. For two identical rowers these are equal-weight averages at delays 0 and qB. The shell speed v and mean thrust T satisfy

    M v′ = T f̄ − Mμ x̄″ − K v²,    ⟨v⟩=U.

We condition on positive periodic solutions with absolutely continuous velocity and periodic relative motion. These assumptions imply uniqueness. Subtract two such solutions and the difference solves a first-order equation with positive damping and forcing equal to a constant thrust difference times f̄. Its periodic solution has that sign if the constant is nonzero, contradicting the matched mean. At equal thrust the homogeneous difference vanishes.

Define V=⟨(v−U)²⟩ and P=K⟨v³⟩. The work metric is BP per period, equivalently P/U per unit distance. It includes the drag on the shell only. Integration and expansion give

    T=K(U²+V),    P/K=U³+3UV+⟨(v−U)³⟩.

### A ceiling for every mixture

Let v₀,T₀ denote synchronized motion, b the translated average of v₀, R the corresponding pointwise variance of translated speeds and w=v−b. Then ⟨w⟩=0 and

    M w′ + K(v+b)w = K R − (T₀−T) f̄.

**Claim 1.** T≤T₀ and V≤V₀. Otherwise the right side is nonnegative with strictly positive integral. The periodic solution would stay strictly positive by the integrating factor formula, an impossibility. Equality requires R identically zero up to null sets.

**Claim 2.** P≤P₀ under either condition below.

1. Both speeds lie in [L,H] with L>0 and H/L≤1+√2.
2. The synchronous trace satisfies min v₀ ≥ BT₀/M.

The first condition was proposed for pairs before the grid. The general mixture statement and second condition followed the grid. Neither criterion is claimed necessary. To prove them let L be a positive lower bound for v₀. The difference between the translated mean cube and b³ is the translated average of (v₀−b)²(v₀+2b), at least 3LR, where v₀ inside the average denotes each translate. It suffices to show

    ⟨C w⟩ ≤ 3L⟨R⟩,   C=v²+vb+b².

Under condition 1, integrate the difference equation where w>0. The derivative of the positive part integrates to zero, so ⟨(v+b)w₊⟩≤⟨R⟩. Since C≥3L² and ⟨w⟩=0,

    ⟨C w⟩ = ⟨(C−3L²)w⟩ ≤ [3(H²−L²)/(2H)] ⟨R⟩.

Indeed (C−3L²)/(v+b) increases in each positive argument, as seen by differentiation. The factor at H,H is at most 3L at the stated ratio.

For condition 2 bound w₊ by integrating forward from the last zero across a positive excursion. On the excursion M w′≤K R, hence w₊≤BK⟨R⟩/M everywhere. By Claim 1 and Jensen's inequality, ⟨v²⟩ and ⟨b²⟩ are both at most T₀/K. This gives ⟨C⟩≤3T₀/K and ⟨Cw⟩≤3BT₀⟨R⟩/M. Take L=min v₀ to finish. This test uses the speed increment corresponding to the entire synchronous thrust impulse per unit mass.

## Registered grid

The [protocol](protocol.md) sets U=4 m/s, M=180 kg, μ≈5/6, K=4 kg/m, stroke rates 20, 30 and 36 per minute, drive fractions d=.30 through .50 by .05, peak-to-peak travel X=.40,.60,.80 m and skew h=−.8,0,.8. Let a be phase in cycles. During drive, with r=a/d, use

    f=(1−cos(2πr))(1+h(2r−1))/d,    x=−X cos(πr)/2.

During recovery use r=(a−d)/(1−d), f=0 and x=X cos(πr)/2. This deliberately simple motion has continuous velocity and piecewise acceleration. Compare q=0,.01,…,.50. The threshold for a primary success was at least one cell where the variance minimum incurs ≥.0001 KU³ more drag power than the power minimum. Each minimizer uses the lowest q within 10⁻¹⁰ of its normalized objective minimum.

**Numerics.** Integrate v+μ x̄′ in phase by a centered periodic antiderivative of BK(⟨v²⟩ f̄−v²)/M. Add U and subtract μ x̄′ each iteration. Four Gauss nodes per panel support cubic interpolation of the derivative. Panel boundaries include acceleration jumps. Over 6,885 solutions, doubling panels from 100 to 200 changed normalized V and P by at most 7×10⁻¹⁶. These are convergence diagnostics, not rigorous numerics. An independent Runge–Kutta shooting check on 153 prescribed schedules initially disagreed by up to .00472 in normalized power because the checking code reused the unshifted negative-skew thrust across all skews. Correcting its indexing reduced the maximum discrepancy to 1.12×10⁻¹¹ across both measures, within 10⁻⁶. See the [review](review.md).

For a numerical check between sampled speeds, the oscillation of v+μ x̄′ is bounded by BT/M via integration of its positive forcing. Hence |v|≤D=U+BT/M+μπX/(2B min(d,1−d)). Pad node extrema by one panel duration times

    (3.6 T/d+K D²)/M + μXπ²/(2 B² min(d,1−d)²).

We used the largest fitted T in each cell for the paired comparison. Six cells (306 comparisons) failed to clear the ratio test with this padding. The largest node ratio alone was 2.701. The second criterion passed all 135 cells using padded synchronized minima, smallest margin 1.036 m/s. No trial exceeded synchronized V or P.

**The primary prediction failed.** In all 135 cells both objectives selected q=.50. Every penalty was zero. The first tied maximum (cell 1) also selected .50 on a .001 grid with 1,000 panels. This limited refinement leaves the continuous optimum unresolved elsewhere. A separate acceleration criterion, minimizing ⟨v′²⟩, selected q=.21 to .24 in 26 cells and .50 in the other 109. All 26 penalties exceeded .0001 KU³. The largest was .06164 KU³ in cell 99 (36 per minute, d=.30, X=.80 m, h=.8). Its acceleration variance fell from 11.47 to 10.86 m²/s⁴ at q=.22 compared with .50, but P/(KU³) rose from 1.02928 to 1.09092. A displacement sensor, an accelerometer and an integrated velocity estimate require separate interpretation. We do not attribute this synthetic example to any experiment.

![Normalized speed and acceleration results for case 99 and follow-up power penalty](figure.png)

**Figure 1.** Left compares 100(P/(KU³)−1) with 300V/U². Middle marks the acceleration and power choices. Right shows the separately constructed motion, including the predicted small-amplitude limit.

## Can the true minimizers differ?

The failed grid prompted a [separately registered analytical test](extension-plan.md). Consider a motion designed to compensate the thrust fluctuations to leading order. With θ=2πt/B set

    y=cos θ+cos(2θ),
    f=(4/3)(1−cos(2θ))² on the first half-cycle, zero otherwise,
    Mμ x″=K U²(f−1)−Mα y′−2KUα y.

The mean acceleration is zero so a periodic velocity of mean zero and a periodic displacement exist. f has mean one. Put δ=α/U>0 and write v=U(1+δu), with ⟨u⟩=0. Eliminate T by the second-moment relation to obtain

    (u−ȳ)′+(2KU/M)(u−ȳ)=(KU/M)δ(⟨u²⟩ f̄−u²).

Here bars average delays 0 and qB. The left-hand linear operator has a bounded periodic inverse on continuous zero-mean forcings by exponential damping. The right-hand map after inversion is a contraction in a fixed bounded neighborhood of ȳ for sufficiently small δ, uniformly in q. Thus u=ȳ+O(δ), with positive corresponding v. The implicit function theorem gives the same convergence through two q derivatives since f has three continuous derivatives. This justifies the following local expansions near an interior minimum.

Set z=cos(2πq), S=⟨u²⟩ and C₃=⟨u³⟩. After shifting the origin of phase, ȳ has first and second harmonic coefficients cos(πq) and z. Multiplying and integrating yields at δ=0

    S₀=(1+z)/4+z²/2,    C₃₀=3z(1+z)/8.

The variance and power objectives after dropping common factors and constants are S and 3S+δC₃. Both limiting minima lie at z*=−1/4. Uniform convergence confines all global minimizers to its neighborhood, where strict convexity holds for small δ because S₀″=1. The minimizers z_V,z_P are unique there. Subtracting the stationarity equations gives

    z_P−z_V = −δ C₃₀′(z*)/3 + o(δ) = −δ/16 + o(δ).

Taylor expansion of 3S+δC₃ about z_P and restoration of δ² then give

    (P(z_V)−P(z_P))/(KU³) = 3δ⁴/512 + o(δ⁴).

Thus in the general momentum model a speed-variance minimum can cost extra hull work. The effect becomes small rapidly.

For B=2 s and other constants as above we solved the centered equation and its z derivative at fixed time. Bisection on [−.45,−.05] found the two stationary points. Composite Gauss collocation split at translated drive boundaries, comparing six panels of five nodes in each smooth interval with twelve panels of six nodes. These numerical roots check local behavior. The proof establishes global optimality for sufficiently small δ without claiming a certified finite cutoff.

| δ | z_V | z_P | Shift / δ | Normalized excess / δ⁴ |
|---:|---:|---:|---:|---:|
| .08 | −.249522 | −.254430 | −.061358 | .005751 |
| .04 | −.249761 | −.252238 | −.061924 | .005804 |
| .02 | −.249880 | −.251125 | −.062211 | .005832 |
| .01 | −.249940 | −.250564 | −.062355 | .005846 |

All reported quantities agreed to 2×10⁻¹² across resolutions. Both final coefficient errors were under .24% against a prespecified 15% limit. Even at δ=.08 the excess is about 2.36×10⁻⁷ KU³, far below the original threshold.

## Limits and next experiment

The grid is deterministic, with no frequency or significance interpretation. The constructed motion permits arbitrary compensating movement. It need not be biomechanically feasible. In the entire analysis thrust amplitude is adjusted to match speed, and motion and normalized thrust shape stay fixed as phase changes. Real crews can change both. The model excludes blade slip, air resistance, unsteady fluid forces, roll, heave, pitch, fatigue and biological costs. Consequently the bounds give no ranking of athlete workload or race times.

A useful external check would measure synchronized thrust impulse and minimum shell speed, then track the same crew under matched mean speeds and prescribed delays. Measure individual thrust shapes and relative body trajectories to check whether translation and rescaling remain credible. Compare integrated speed moments and drag work separately from acceleration and from athlete work. This would test applicability of the ceiling without inferring efficiency from a reduction in one fluctuation measure.

The [replay archive](README.md) contains all inputs and outputs. A mathematical note could be considered for *Sports Engineering* after deeper prior-art and physical review. Calculations and draft were produced by AI. No authorship, instrument design or patent claim is made.
