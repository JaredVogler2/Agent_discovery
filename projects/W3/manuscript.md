# How much absorption can microphone reversal resolve in an impedance tube?

Mathematical methods draft · 28 December 2026 · Suggested venue: Applied Acoustics

## Abstract

Representing two complex pressures by their direction permits a finite-error question even at a pressure node. We find the largest difference in passive absorption compatible with the same noisy data at a single frequency, with unknown source amplitude per run and a common unknown relative phase that reverses upon switching microphones. In a lossless plane wave this worst-case bound equals the bound with known phase. Complementary spacings achieve optimal separation among all common-midpoint layouts restricted away from quarter wavelength. Sharing a port across spacings incurs a quantifiable penalty. For spacing phases 30° and 150° and angular error 0.5° per run, the largest hidden gap is 0.1304 around a common midpoint, 0.2171 with a common port and 0.2297 for a repeated 30° spacing. These are analytic limits checked on modeled pressures. The error and alignment assumptions require physical validation.

## Model

Two-microphone methods and switching are established. [Bodén and Åbom](https://doi.org/10.1121/1.393542) studied errors in transfer functions and geometry. [Doutres et al.](https://arxiv.org/abs/1008.0975) discuss switching for phase mismatch. [Chen and Xiang](https://arxiv.org/abs/2401.11020) examine dissipation and acoustic centers. Our narrower question concerns exact worst-case ambiguity under an angular error budget. The [source review](sources.md) details related methods and access limits.

Let k be the known real wavenumber, d the separation, θ=kd and 0<θ≤π/2. With forward wave exp(ikx), write r for the pressure reflection coefficient at a reference point. Lossless propagation changes only its phase under translation. Hence passive absorption A=1−|r|² is independent of unknown distance to the sample. For ports centered on that point, pressure up to complex scale is

    vθ(r) = (exp(−iθ/2)+r exp(iθ/2), exp(iθ/2)+r exp(−iθ/2)).

After sorting by position, multiply the second entry by exp(iσδ), σ=±1 in the two microphone orders. Gains are calibrated, delay phase δ is common and each run permits a different nonzero complex source scale. The sample and medium remain unchanged.

The projective angle between two pressure lines is

    d(u,v) = acos(|u* v|/(‖u‖ ‖v‖)) = asin(|det(u,v)|/(‖u‖ ‖v‖)).

Here u* denotes conjugate transpose. The angle survives a zero at one port. Both cannot vanish when sin θ≠0. A Euclidean perturbation up to η<1 times the vector norm permits angle up to asin η, since the least residual to a line is the norm times the angle's sine. This assumes control relative to pressure-pair strength. Background noise may violate it.

Allow an observed line within ε of each true line. Two worlds admit identical observations iff every corresponding angle is ≤2ε. Necessity follows from the spherical triangle inequality after aligning phases to the intermediate line. For sufficiency align unit representatives to have nonnegative real inner product. Their sum bisects the angle. Each run permits its own errors. Taking the midpoint of feasible absorption extremes achieves worst absolute error at most half the maximum diameter. Indistinguishable pairs force that error.

## Theorem

Let g in [0,1] be a required difference in absorption. Set t=√(1−g), β=π/4−atan t, s=sin θ and c=cos θ. Minimize the largest corresponding angle over two worlds differing by at least g. Each may choose its own delay.

1. One swapped spacing, including repetitions, gives D₁=atan(tan(θ/2) tan β).
2. Two swapped spacings θ and π−θ with known midpoint displacement h common to both worlds, q=kh and |q|≤π/2−θ, give

       D₂(q) = asin( s(1−t) / √[(2+2b)(1+t²+2bt)] ),   b=c sin |q|.

At q=0 this gives asin(s sin β). At a shared first port q=π/2−θ and b=c². The same minima hold when delay is known. For g>0 and 0<θ<π/2, the centered pair gives strictly greater separation than the shared-port pair, which beats a repeated single spacing.

### Proof

Write r,u for the coefficients with ρ=|r|≥τ=|u|, so ρ²−τ²≥g. Define N(r)=‖vθ(r)‖²/2=1+ρ²+2c Re r. For ideal pressures (a,b₀) and (f,j), put

    J = (aj−b₀f)/2 = i s (r−u),
    K = (aj+b₀f)/2 = 1+ru+c(r+u).

With delay difference Δ the two determinant magnitudes divided by two are |cos(Δ/2)J ± i sin(Δ/2)K|. Their maximum is at least the root mean square

    √(cos²(Δ/2)|J|² + sin²(Δ/2)|K|²).

Dividing by √(N(r)N(u)) converts the bound into a sine. Both terms are needed because of the possible reversed sign of the transfer function.

**Single spacing.** The normalized |J| is at least

    s(ρ−τ)/√[(1+ρ²+2cρ)(1+τ²+2cτ)].

For fixed ρ this decreases with τ. With τ=√(ρ²−g), the numerator is nonincreasing and denominator increasing in ρ. The minimum occurs at ρ=1, τ=t. Taking r=1,u=t attains equality. The first vector has identical components. The second has conjugate entries differing in argument by twice D₁. Thus the minimum sine is sin D₁.

The normalized |K| compares one pressure line with the other's second component negated. Im(conj(a)b₀)=s(1−ρ²) is nonnegative by passivity and changes sign under negation. A shortest path between the lines therefore crosses the boundary of real projective lines where this quantity vanishes. Such a path follows a great circle between phase-aligned unit representatives. Its length is at least the distance from the second line to that boundary. For normalized (f,j) this distance is ½ asin(2|Im(conj(f)j)|). Indeed, maximizing the squared projection onto a real unit vector gives the larger eigenvalue of the real part of the rank-one projector, with trace 1 and determinant Im(conj(f)j)². Here the arcsine argument is s(1−τ²)/N(u), at least s(1−t²)/(1+t²+2ct). The angle is at least D₁ by the double-angle identity. Both terms in the root mean square thus suffice. Equal delays attain D₁.

**Two spacings.** Reference r,u halfway between the midpoints. At spacing θ rotate both by exp(iq), and at π−θ by exp(−iq). Write ± for the settings, using c and −c respectively. Both |J| equal s|r−u|. Multiply the K terms by exp(∓iq) before averaging. Linear terms cancel, leaving cos q (1+ru). The average of their magnitudes is at least

    cos q (1−ρτ) ≥ s(ρ−τ),

since cos q≥s and 1−ρτ−(ρ−τ)=(1−ρ)(1+τ). The same lower bound holds for average |J|. Convexity of the Euclidean norm gives an average of the two root mean squares at least s(ρ−τ). This step uses the same Δ across spacings.

The mean of N₊(r), N₋(r) is 1+ρ²−2c sin q Im r, at most 1+ρ²+2bρ. By Cauchy–Schwarz the average of √(N±(r)N±(u)) is bounded by the geometric mean of the two corresponding bounds. The largest normalized determinant is at least the ratio of the averaged numerator to the averaged denominator. Again ρ=1, τ=t minimize the resulting lower bound. For q≥0 set r=−i,u=−it and equal delays. Both norms and both ordinary determinants attain equality. Conjugate the coefficients for negative q. At q=0 either imaginary orientation works. At a shared first port the same witness referred to that port is r=1,u=t. Finally D₁ has the same sine formula with b=c, proving the strict ordering by 0<c²<c<1. □

**Design corollary, derived after registration.** Suppose all admissible phases φ lie in (0,π) and satisfy sin φ≤sin θ. For any number of trials centered at one point, r=i,u=it with equal delays gives sine separation sin φ sin β in every trial. The centered complementary pair therefore attains the best possible worst-case separation under that restriction. If quarter wavelength is available, that single swapped spacing already attains the unrestricted common-center optimum. The gain from extra ports is specific to off-quarter-wave constraints.

With just one channel order at one spacing and arbitrary delay, r=1 gives equal pressures while r=0 gives ratio exp(iθ). Shifting the latter delay by −θ makes them identical. The ambiguity then spans [0,1] even at zero error.

## Numerical tests and design consequences

The [primary protocol](protocol.md) specified θ=5°, 15°, 30°, 45°, 60°, 75°, 90° and eight absorption gaps from .001 to 1. For each setting we tested 20,000 random pairs at the exact gap and a 36×36×24 grid of two reflection phases and a delay difference. No violation exceeded 10⁻⁹ radians. For both designs combined, maximum absolute differences from prediction were below 5×10⁻¹⁶ radians for the grid minima, explicit witnesses and twice their midpoint radii. [Exact zero controls](nodes.txt) included 224 comparisons with either first or second pressure set to zero at a theoretical node. The complementary witness at quarter wavelength has one such zero for the fully reflecting surface.

A separately registered [offset check](offset-plan.md) used the same counts per setting at five displacements including both extremes. All 280 predictions survived. At the positive extreme, directly computing pressures at positions 0, d, λ/2−d agreed to within 2×10⁻¹⁶ radians. The [second implementation](review.md) used Sobol designs and attaining pairs at the original and displaced settings. Numerical tests seek counterexamples. The proof supplies the global guarantee.

![Shared and centered ports, with worst absorption ambiguity versus spacing](figure.png)

**Figure 1.** Left, port coordinates for phases 30° and 150° at 1 kHz with sound speed 343 m/s. Ticks on each pair mark midpoints. Right, largest g with D≤2ε at ε=0.5°. Lines join tested designs. Each spacing uses both channel orders. Repeating the same spacing cannot reduce a deterministic bound because the same admissible error can recur.

| Phase | Short and long separation (mm) | Repeat | Shared | Centered |
|---|---:|---:|---:|---:|
|15°|14.3 and 157.2|.4134|.4082|.2372|
|30°|28.6 and 142.9|.2297|.2171|.1304|
|60°|57.2 and 114.3|.1139|.0959|.0775|
|90°|85.8 and 85.8|.0674|.0674|.0674|

At 30° the change from three to four distinct ports matters more than the change from repeated two-port measurements to three ports. The centered maximum ambiguity .1304 corresponds to absolute minimax error .0652. [All error levels](offset-limits.csv) use the same inversion, saturating at g=1 if D(1)≤2ε.

## Sensitivity and limits

The exact result assumes known geometry, matched gains and a common delay across swaps. A conservative [stress calculation](sensitivity.csv) allows the second midpoint to shift independently in each world by up to 1 mm. The local reflection phase shifts by at most 2k mm when k is expressed per mm. Differentiating the pressure line with respect to that phase gives angular speed sin θ ρ/N(r), at most ½ cot(θ/2) since N≥1+ρ²−2cρ. Thus add k cot(θ/2) radians to each second-spacing error budget. Changing one channel by gain G or its reciprocal adds at most |log G|/2 radians, since the speed in log gain is the product of the two normalized component magnitudes. For G in [.99,1.01] this adds at most 0.288°. Use the larger budget for both settings to invert D₂(0), then cap the resulting ceiling by the single-spacing bound with gain uncertainty alone.

At 30° the motion allowance is 3.92°. For ε=.5° the conservative combined ceiling is .3378, equal to the first-spacing ceiling. This calculation cannot guarantee a remaining advantage. It does not show that such a large ambiguity is attainable. A measured fixed offset can instead use the exact theorem within its stated range.

With propagation loss even exact local measurements can fail to determine surface absorption. Let propagation over length L multiply each traveling amplitude by exp(−aL) in modulus. Two possible surfaces lie beyond all ports at L₁<L₂ from a common upstream reference, in the same medium a>0. Set the farther reflection modulus to 1 and the nearer to exp(−2a(L₂−L₁)). Choose phases compensating the round trip. Both give identical complex reflection at that reference and therefore throughout the shared measurement section. Their surface absorption difference is 1−exp(−4a(L₂−L₁)). Even known a cannot remove unknown distance here.

The design is frequency specific. A fixed hardware pair is generally complementary only at selected frequencies. Weak pressure, spatial averaging, port loading, mismatched acoustic centers, changed samples and higher modes can violate this model. A laboratory test should use independently calibrated repeated pressure vectors, including node placements, to check whether a common angular budget remains plausible across spacings before applying these limits.
