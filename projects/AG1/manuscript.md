# One-sided wave power from two directional harmonics

*Mathematical methods and a twelve-snapshot illustration · 28 December 2026 · draft*

## Abstract

Signed wave power through a line uses the first directional harmonic. Power incident on one face depends on the positive part of a cosine. We reduce its sharp admissible range under two harmonics to three unknowns, a ball after a change of variables and two second-order cones. We give elementary endpoint criteria, atomic constructions and a sharp universal width of one eighth of omnidirectional power. In 12 observations from the Torrey Pines Outer archive the south-facing median interval width was 5.27% of selected-band power, but the median paired difference from a west-facing normal was 1.68 percentage points. This failed the prespecified two-point criterion. Constraining pairs of faces to the same directional distribution reduced median relative interval width to .884 of its unconstrained value. None of three ambiguous comparisons acquired a fixed order. The analysis conditions on measured coefficients. It makes no structural or annual resource prediction.

## Motivation

The [Lygre–Krogstad maximum-entropy estimate](https://doi.org/10.1175/1520-0485%281986%29016%3C2052%3AMEEOTD%3E2.0.CO%3B2) supplies a directional distribution compatible with two harmonics. Other reconstruction methods include [maximum Shannon entropy](https://doi.org/10.1016/j.apor.2023.103830). A compatible distribution does not establish that an engineering functional is identified. [SwellArc](https://github.com/loaff123/swellarc/blob/main/REPORT.md) already bounds sector energy from buoy moments using directional measures and angular optimization. [Yang and Xie](https://arxiv.org/abs/1605.02431) give a general theory of trigonometric moments on arcs. We study cosine-weighted incoming flux, its special low-dimensional geometry and comparisons of differently oriented faces sharing an incident spectrum. See the [source review](sources.md) for overlap and access gaps.

## Single-frequency geometry

Let θ be the incoming source bearing relative to a face normal pointing toward the source side. Define X=cos θ, Y=sin θ and Z=(1,X,Y)ᵀ. If the two complex harmonics in this frame are m₁ and m₂, set x+iy=m₁, a=(1+Re m₂)/2 and b=Im m₂/2. Thus

    M = E[ZZᵀ] = [[1,x,y],[x,a,b],[y,b,1−a]],
    c = E[XZ] = (x,a,b)ᵀ,     F=E[max(X,0)].

The signed projection x subtracts arrivals from the opposite side. F ignores those arrivals. Both concern ideal directional energy passing a point. No assumptions about wave breaking, refraction, reflection by an actual structure or absorption are included.

### Arc criterion

An unnormalized moment matrix H of this form has H₀₀=H₁₁+H₂₂, using indices 0,1,2. For an arc centered at ψ with half-width γ put l=(−cos γ,cos ψ,sin ψ)ᵀ. The arc consists of points lᵀZ≥0. H has a representing measure on it exactly when H is positive semidefinite and Hl belongs to

    C = {(s,u,v) : s≥√(u²+v²)}.

This is the order-two real form of frequency-selective moment constraints. Necessity follows by integrating Z weighted by lᵀZ. For sufficiency first consider singular H. A zero matrix needs no mass. Otherwise normalize by total mass. Rank one is a point on the unit circle by the trace relation. At rank two the mean vector has covariance of rank one, with trace one minus squared mean length. The line along its nonzero eigenvector through the mean intersects the circle in a chord. Weights matching the mean automatically give that same covariance by the trace relation. If the two weighted contributions to Hl have first coordinates r₁,r₂, its first coordinate squared minus squared spatial norm equals 2r₁r₂(1−cos(θ₁−θ₂)). Cone membership forces both nonnegative. Thus the atoms lie on the arc. For positive definite H choose an endpoint Z₀ of the arc and subtract Z₀Z₀ᵀ/(Z₀ᵀH⁻¹Z₀). The result is singular positive semidefinite with the same trace relation and same Hl, since lᵀZ₀=0. Adding back the endpoint proves the claim with at most three atoms per arc.

### Three-variable reduction

**Proposition.** For M positive definite the exact feasible set of h=E[|X|Z] is

    hᵀ M⁻¹ h ≤ a,      h+c ∈ C,      h−c ∈ C.

The endpoints are the extrema of (x+h₀)/2. Every feasible h admits at most six atoms. The first condition follows from the positive semidefinite Gram matrix of Z and |X|. The other two follow by weighting Z with |X|±X.

For sufficiency set v₊=(c+h)/2 and v₋=(c−h)/2, with spatial X entries a₊,a₋. The ellipsoid implies |h₁|≤a by Cauchy–Schwarz. Equality forces h=±c, and the whole matrix then belongs to the corresponding semicircle by the arc criterion. Otherwise a₊,a₋>0. Define

    Bᵢ=vᵢvᵢᵀ/aᵢ,      R=M−B₊−B₋.

The residual R is positive semidefinite and has zero X row and column. Indeed the block Gram matrix with blocks M, [c,h] and [[a,h₁],[h₁,a]] is positive semidefinite. Taking the Schur complement of M leaves diagonal entries 0 and a−hᵀM⁻¹h and zero off-diagonal entries. Changing the last two coordinates to half-sum and half-difference diagonalizes their block to a₊,a₋. Taking the other Schur complement gives R.

Write τ(B)=B₀₀−B₁₁−B₂₂. Both τ(Bᵢ) are nonnegative by the two cone conditions. Split R in proportion to these two values, equally if both vanish. Adding the respective shares to Bᵢ gives H₊,H₋ with τ=0. Their X columns remain v₊,v₋, so ±H±(0,1,0)ᵀ belong to C. Apply the arc criterion on each semicircle. The two measures combine to M and the difference of their X columns is h. This proves sharpness.

Numerically h=√a Lz with LLᵀ=M converts the ellipsoid to ‖z‖≤1. For an interior point one can subtract the largest possible isotropic matrix component from M and represent the singular remainder by a chord. The isotropic portion strictly satisfies all three constraints. [The implementation](moments.py) mixes toward this interior when a solver point is too close to a boundary to recover atoms reliably.

### When simple bounds are sharp

The [follow-up](joint-plan.md) registered the following checks after the single-face results. Let r=√(a²+b²), t=E|X|. Then

    max(|x|,r) ≤ t ≤ √a.

The lower bound uses the norm of E[X(X,Y)] and the upper bound is Cauchy–Schwarz.

- If |x|≥r, the semicircle criterion permits all mass on one side and the lower bound is attained. Otherwise equality at r requires every non-grazing direction to be ±(a,b)/r by equality in the norm bound. Those two masses sum to r²/a and differ by xr/a, which is feasible since |x|<r. The remaining mass can go on (0,±1) exactly if |y−xb/a|≤1−r²/a. These assignments reproduce the full moment matrix.
- Upper equality requires |X|=√a almost surely. At X=±√a assign total probabilities (1±x/√a)/2. Within each group Y takes values ±√(1−a). Their contributions to E Y must be (y±b/√a)/2. Existence is equivalent to |√a y±b|≤√(1−a)(√a±x) for both signs.

Using only x and a gives the wider interval [(x+max(|x|,a))/2,(x+√a)/2]. Its lower endpoint is realized for |x|≤a by masses at 0 and ±1 matching x,a. For |x|>a put probability x²/a at a/x and the rest at zero. The upper uses ±√a. Thus even before the remaining moments the width is at most (√a−a)/2≤1/8. Equality survives all four moments at x=y=b=0 and a=1/4. For the minimum put 1/8 at each horizontal pole and 3/8 at each vertical pole. For the maximum use equal masses at (±1/2,±√3/2) with independent signs. The same ceiling applies to a weighted average. With zero first and second harmonics the interval is [1/4,1/(2√2)], containing the uniform result 1/π. A known single direction fixes all mass there by equality in the unit-vector mean bound, even though the inverse-matrix formula then does not apply.

## Field illustration

### Design

The [primary plan](protocol.md) fixed twelve approximately monthly archive rows spanning January–December 2025 at CDIP station 100p1, Torrey Pines Outer, California. The source is the [Coastal Data Information Program](README.md), Scripps Institution of Oceanography, UC San Diego. CDIP is primarily supported by the U.S. Army Corps of Engineers with station partner CDBW. The [archive metadata](station.das) describe 1600-second samples and directional coefficients relative to true north. The panel uses original indices 414000:1440:429840 without replacement, with no inference to a monthly or annual average.

At each of 21 band centers from .05 through .20 Hz, rotate aⱼ+i bⱼ by exp(−ijN) for normal N in clockwise [from-bearing](https://cdip.ucsd.edu/m/documents/glossary.html#wave-direction) coordinates with angles converted to radians. For spectral variance density S, band width df and frequency f use weights proportional to S df/f. This is midpoint deep-water group velocity weighting since the common factor ρg²/(4π) cancels. Deployment depth metadata span 549–571.96 m. Even the .05 Hz deep-water wavelength is about 625 m. The result is a fraction of omnidirectional power in the selected band only. Each frequency may have its own directional distribution, so weighted extrema are attainable by simultaneous binwise choices.

All 12 rows and 252 bands passed primary quality flags, positive spectral weights, coefficient range, angle and matrix checks. The maximum first-moment angle discrepancy was below .000016°, against 1° allowed. The minimum eigenvalue exceeded .0024, against 10⁻⁶ required. The direction and coefficients derive from common processed observations, so this agreement checks convention only.

For comparison the Burg estimate has angular density proportional to

    |1−p exp(−iθ)−q exp(−2iθ)|⁻²,
    p=(m₁−m₂ conjugate(m₁))/(1−|m₁|²),   q=m₂−p m₁.

The registered comparator sampled 4096 equispaced angles and checked the two complex moments with refinement available. The largest moment error across scenarios was below 6×10⁻¹⁴. Following a [published software warning](https://github.com/loaff123/swellarc/blob/main/REPORT.md) about narrow peaks we checked integration separately. With distinct roots l,k of λ²−pλ−q=0 inside the unit disk, higher Burg moments are A lⁿ+(1−A)kⁿ by the two-term recurrence, A=(m₁−k)/(l−k). The positive cosine has constant term 1/π, first term X/2 and even coefficients 2(−1)^(j−1)/(π(4j²−1)) at order 2j. Summing yields

    F_B = 1/π + x/2 + (2/π) Re[A G(l)+(1−A)G(k)],
    G(z)=((z+1/z) arctan(z)−1)/2.

All computed roots were nonzero, separated by at least .28 and had modulus below .993. The [post-result check](mem_check.txt) differed from the grid by at most 2.75×10⁻⁶ per bin and 5.91×10⁻⁷ after aggregation. Both versions remained inside the sharp ranges. The figure uses the original grid.

### Results

**The primary prediction failed.** Median south-facing width .05274 cleared .05. Its median paired excess over west-facing width was .01682, below .02. The south width was greater at 10 of 12 snapshots. Subtracting medians would yield .02641, which answers a different question. Each table column gives its own median.

| Normal | Signed net | Lower | Burg | Upper | Width | Width range |
|---|---:|---:|---:|---:|---:|---:|
| 180° | .3412 | .4311 | .4627 | .4817 | .0527 | .0204–.0763 |
| 225° | .6680 | .6680 | .6748 | .6857 | .0163 | .0080–.0335 |
| 270° | .5771 | .5811 | .5994 | .6237 | .0263 | .0099–.0479 |
| 315° | .1728 | .3790 | .4102 | .4268 | .0385 | .0257–.0705 |

Sensitivity to face selection is consequential. Rotating all normals by −5° gave .05141 and .02152 for the two primary statistics, while +5° gave .05392 and .01158. Mixing 1% uniform angular mass into the reported coefficients gave .05692 and .01668. These are alternative scenarios and do not model calibrated measurement error.

Across 1,008 nominal bin-face cases the analytical lower shortcut was tight 672 times, upper 154 times and both 99 times. The largest predicted-equality error was below 2.2×10⁻¹¹. [Nine strict cases](controls.txt) had gaps under 10⁻⁶, too small for that tolerance to distinguish numerically. The largest bin width was .12375, close to the theoretical .125 ceiling.

![Incident-power envelopes and ambiguous face comparisons](figure.png)

**Figure 1.** Each row in the left and middle panels denotes one observation in the indicated month. Scalar intervals use only the projected x,a. The right panel shows every case in which independent subtraction includes zero. Allowing only one spectrum per bin narrows all three comparisons, but both signs remain feasible.

## Sharing a spectrum between faces

The [follow-up](joint-plan.md) asked whether two overlapping marginal envelopes still imply an ambiguous ranking. For each unordered pair N,J take N<J and optimize F_N−F_J directly. The two positive cosines change branches at four angles. On each intervening arc the objective is linear in the first moments. Assign one unnormalized moment matrix to each arc, impose the arc criterion and constrain the sum to equal the original M in compass coordinates. The piecewise objective agrees at every shared boundary, so any assignment of endpoint atoms gives the same result there. This is an exact semidefinite formulation.

The median ratio of this interval's width to that from independent marginal subtraction was .8844 across 72 comparisons (range .6750–.9969), passing the .90 criterion. Only three marginal intervals contained zero. The separate prediction that at least one would have a joint margin of .001 **failed**. Each joint interval admitted both signs.

| Snapshot and faces | Separate interval | Same-spectrum interval | Burg difference |
|---|---:|---:|---:|
| April, 180°−270° | [−.0375,.0524] | [−.0177,.0481] | .0171 |
| June, 180°−315° | [−.0407,.0173] | [−.0395,.0136] | −.0136 |
| December, 225°−270° | [−.0548,.0116] | [−.0546,.0107] | −.0191 |

These pairwise intervals need not be simultaneously attainable across all pairs.

## Numerical checks

We evaluated 8,064 single-face endpoints over four scenarios with Clarabel. Of these, 1,708 returned AlmostSolved. The maximum reconstructed atom error in moments, unit circle, weights or flux was under 2×10⁻¹⁴. Dual cone multipliers were shifted into their cones and the objective allowance increased by the stationarity residual norm because ‖z‖≤1. The largest reported gap was 8.21×10⁻⁹ or less. A [separate angular LP](review.md) checked every nominal band with a 32,768-point dual verification grid and between-node curvature bound. Maximum integrated endpoint discrepancy was below 8.34×10⁻⁷ against 10⁻⁴ required.

In the joint program the norm of each five-component moment vector is at most √3 times arc mass. Hence √3 times the largest block residual norm covers the residual contribution to the dual objective. Among 3,024 endpoint solves 187 returned AlmostSolved. Maximum reconstructed moment or flux error was 1.44×10⁻⁷ or less. One band exceeded the 10⁻⁶ dual-gap target at 1.1231×10⁻⁶. At index 426960, faces 180° and 225°, bin 21, the upper estimate −.3648866596 fell about 5.5×10⁻⁸ below the [higher-resolution LP bracket](audit.txt). A [quarter-turn coordinate retry](retry.txt) produced −.3648866032 inside that bracket with a gap below 2.3×10⁻¹⁰. We retained the original estimate in the tables. Its change on retry would alter the integrated fraction by less than 3.3×10⁻⁹. All 72 original integrated intervals agreed with the separate LP within 10⁻⁶. These numerical checks use floating point and solver tolerances. The continuous theorems concern exact inputs.

## Limits and next step

Measurement sampling error, directional processing, missing frequencies and independence of adjacent bins can matter more than solver error. Atomic extremes need not resemble physically smooth seas. The snapshots are a deterministic convenience panel at one deep-water buoy. No station transfer, long-term resource estimate or validation against measured loads follows. A stronger validation would use concurrent directional array records, propagate reported coefficient tolerances and compare observed and feasible power under explicit directional smoothness constraints.

The [replay package](README.md) includes extracted observations, methods and diagnostics. A methods contribution could be evaluated for *Applied Ocean Research* after a fuller comparison to existing moment optimization and buoy applications. AI-generated computations and draft. No authorship, patent or engineering deployment claim is made.
