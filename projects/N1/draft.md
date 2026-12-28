# Counting origins from first-arrival order on a receiver ring

Methods note for technical review · 28 December 2026 · Potential venue *Signal Processing*. Authorship and priority open.

## Abstract

A delayed second origin can change the first-arrival order across receivers. How much can this reveal without a calibrated radial travel law? We show that the fewest compatible sources with independent nondecreasing radial arrival functions equals the fewest points meeting a family of open regions. A circular array reduces this question to hitting bearing arcs. The result is sensitive to directional propagation. With no lower bound on origin radius, every positive allowance for elliptical anisotropy admits exactly the same orders, given unrestricted radial response. If one diameter arrives strictly before another, the radius of a compatible single origin must be below a sharp bound. In a second synthetic array experiment this restriction combined with harmonic order feasibility excluded one origin on 824 of 1,200 directional two-origin scenes, with no false exclusions on 400 directional one-origin scenes. An isotropic comparison at the original timing tolerance falsely excluded 328. These simulations have no field calibration and do not identify delays.

## Motivation and scope

Physical tsunami studies can invert tide-gauge and offshore waveforms [1]. When only uncertain first arrivals remain, the earliest wave at each receiver may come from a different origin. Localization by distance rankings is established [2], as is time-of-arrival inference for multiple sources [3]. Our question is one of compatibility under explicit information loss. We allow unknown speeds, delays and even distinct monotone arrival laws at different sources. The resulting exclusion test is conservative for constant-speed radial propagation. A fit need not be physically plausible.

Let receiver i at position $x_i$ have a closed arrival interval $[L_i,U_i]$. Source j at $y_j$ produces arrival $g_j(\|x_i-y_j\|)$ with a finite continuous nondecreasing function $g_j$ that includes the origin time. The first arrival is the minimum across sources. There is no speed bound, station-specific calibration or restriction to a physical origin region. A common time shift is immaterial.

## Minimum number under radial propagation

**Proposition.** For each i form

$$
C_i=\bigcap_{j:L_j>U_i}\{y:\|y-x_i\|<\|y-x_j\|\}.
$$

The fewest compatible origins equal the fewest points meeting all $C_i$. Each region is an intersection of open half-spaces, or all space if there are no forced later receivers.

**Proof.** A source producing the first arrival at i must belong to $C_i$. Otherwise its time at some forced later j would be no greater than its time at i. Conversely, at each selected point sort receivers by distance. At each distinct distance assign the largest lower bound among receivers no farther away, including all tied receivers. Interpolate linearly between those assigned values and constantly beyond them. This gives a nondecreasing law respecting every lower bound. A receiver i covered by this point gets a value no higher than $U_i$, since every strictly later receiver is farther away. Taking the minimum across the selected points completes the construction. The proof relies on allowing separate travel laws.

On a circle every comparison is a strict inequality on a dot product with the source bearing. The permissible directions form an open semicircle containing the direction of i. Their intersection is a single arc or the full circle. For n equally spaced receivers the possible boundaries occur at multiples of $\pi/n$. A boundary direction can be perturbed without losing any strict inequalities already satisfied. The center satisfies only empty sets of comparisons. Thus it suffices to try the $2n$ sector midpoints. Fix one hit in a shortest arc, trying each of its sectors. The unhit arcs unwrap to intervals. Choose the earliest right endpoint and discard every interval containing it until none remain. Replacing any hit in the first interval by that endpoint cannot lose another interval meeting the old hit, since its right endpoint is no earlier. Minimizing over the first choice gives the exact answer.

**Weaker baseline.** For any time t mark $U_i\le t$ early and $L_i>t$ late, removing the unknowns. Each source covers a contiguous arc of early-enough positions, so each remaining early run requires a distinct source at that time. Taking the largest run count over upper endpoints suffices, since adding late observations never occurs as t increases. Count at least one overall. The run count can miss constraints linking different time levels. For example, exact arrivals $(0,0,0,1,1,2)$ around a regular hexagon require two sources despite a run bound of one.

## Why allowing directional speed changes the problem

Directional source-location models are established [4], and quadratic distance comparisons are familiar in metric learning [5]. Here we use a normalized receiver radius of 1 and an elliptical distance with positive definite matrix

$$
A=\begin{pmatrix}1+a&b\\ b&1-a\end{pmatrix},\qquad \sqrt{a^2+b^2}\le\kappa<1 .
$$

Overall scaling is absorbed in the travel law. For a receiver $u=(\cos\theta,\sin\theta)$ put $h(u)=(\cos2\theta,\sin2\theta)$ and $z=-2Ay$. Apart from a constant common to all receivers, squared distance is

$$
z\cdot u+(a,b)\cdot h(u).
$$

**Order discontinuity.** For any $\kappa>0$, one origin is possible precisely when a linear combination of these four harmonic features strictly respects every forced comparison. Necessity follows by expansion. Given any solution, multiply its four coefficients by a common positive factor small enough to meet the bound. Then $A$ is positive definite and $y=-A^{-1}z/2$ realizes the order. The preceding monotone interpolation fits the intervals. This is why all positive bounds give identical order feasibility. The construction may place the origin arbitrarily near the center and require a steep travel law.

At $\kappa=0$ only first harmonics remain. On the four cardinal receivers the two first harmonics, cosine of twice the angle and a constant already span arbitrary sampled values. Alternating exact arrivals $(0,1,0,1)$ therefore fit any positive bound, yet no isotropic single origin can fit them. This conclusion depends on the free origin and unconstrained radial law.

**Radius restriction.** Suppose both receivers at $\pm u$ must be earlier than both at $\pm v$, for distinct unit diameters. Write $D=|\det(u,v)|>0$. Their squared distances imply

$$
|z\cdot u|+|z\cdot v| < (a,b)\cdot[h(v)-h(u)]\le 2\kappa D .
$$

Inverting the matrix with rows u,v and applying the triangle inequality gives $D\|z\|\le |z\cdot u|+|z\cdot v|$. The least eigenvalue of A is at least $1-\kappa$. Consequently

$$
\|y\|<\frac{\kappa}{1-\kappa}.
$$

For perpendicular diameters along the axes set $A=\operatorname{diag}(1-\kappa,1+\kappa)$ and put y on the first axis at radius r. The squared distance separation after dropping the common constant is $2\kappa-2r(1-\kappa)$, strictly positive exactly below the stated threshold. An increasing law realizes strict times. This proves sharpness for the separated-pair condition. When a lower radius at least this large is independently justified, detection of any such separated pairs rules out one origin. Passing this test and the harmonic test together is only necessary for a fit subject to the radius restriction.

## Synthetic experiments

### Radial screen and its failure under distortion

The [first plan](protocol.md), committed at 1e83dd3, specified all 4,096 six-receiver records over four integer times, each tested at half-widths 0 and 1/2. Greedy arc hitting agreed with exhaustive fitting of distance orders, including tied directions and center, for all 8,192 cases. The run bound never exceeded the exact count. It returned one when two were required on 588 exact and 336 widened records.

We simulated a flat-plane ring of 24 receivers at 150 km, with origins at radius 90 km and radial travel speed 0.2 km/s. Two-origin separations were 30° through 180° in 30° steps. Delays were 0, 120, 240 or 360 seconds. A uniform origin bearing, a shared integer clock error and independent bounded receiver errors were drawn per scene. Rounding to seconds left at most 20 seconds of receiver error. Anisotropic versions of each scene used the same noise but stretched and contracted displacement by factors 1.10 and 0.90 on randomly rotated axes. The maximum range of 240 km permits an additional error allowance of 120 seconds relative to radial propagation. Neither tolerance estimates actual ocean-model uncertainty.

|Travel and tolerance|False exclusions / 1,000 single|Exclusions / 6,000 pairs|Run bound excludes / 6,000 pairs|More than two required / 6,000 pairs|
|---|---:|---:|---:|---:|
|Radial ±20 s|0|4,938|4,290|0|
|Elliptical ±20 s|799|5,741|4,310|1,432|
|Elliptical ±140 s|0|2,755|2,001|0|

The radial test detected all 2,250 registered cases at separations ≥120° and delays ≤240 s under radial propagation, as did the run count. The stronger order test gained 648 detections overall in other strata. At 60° and 240 s it detected 250/250 versus 5/250 by runs. At 30° and 240 s neither detected any. No common clock shift changed a decision. A [separate implementation](review.md) regenerated all 336,000 receiver times and used subset recursion to reproduce the counts. The large false-exclusion rate under misspecification motivated a model-aware test.

### Directional follow-up on new simulations

The [second plan](ellipse-plan.md), committed at 192162a after the first results, changed the random seed, retained 400 singles and used 50 pairs per stratum. The trace-normalized elliptical metric has anisotropy at most 20/101. For the diameter test we assumed an independently supplied minimum normalized origin radius of 0.5, exceeding 20/81. The simulated radius was 0.6. This information is additional to the arrival intervals.

For the harmonic test a linear program maximized the minimum forced difference under coefficient magnitudes at most one. Strict feasibility is equivalent to a positive margin since coefficients can be scaled. We verified integer-scaled primal witnesses and positive dependencies among at most five comparison rows for rejection. A positive combination of rows summing to zero precludes a common strictly positive projection. The 24-gon permits exact arithmetic in the field generated by √2 and √3. All 3,200 fits or rejections were resolved, with 1,305 exact dependencies across both propagation versions. The [post-result check](lead_ellipse.txt) reassessed the recorded witnesses numerically. All four-receiver enumerations passed. Exact perpendicular examples at three anisotropy bounds met the strict diameter inequality just below the threshold and tied at it.

|Single-origin test|False exclusions on 400 elliptical singles|Exclusions on 1,200 elliptical pairs|Exclusions on 1,200 radial pairs|
|---|---:|---:|---:|
|Radial ±20 s|328|1,150|1,004|
|Radial ±140 s|0|547|543|
|Harmonic ±20 s|0|722|583|
|Diameter ±20 s|0|600|600|
|Either harmonic or diameter|0|824|800|

All methods retained all 400 radial singles. For elliptical pairs the combined test gained 102 cases over harmonic alone and 279 over widening, while losing two relative to widening. This is a conditional comparison under two different uncertainty models. The wider allowance needs no minimum radius.

![Single-origin rejections in the second synthetic experiment](ellipse.svg)

**Figure 1.** All counts are simulated. The left panel gives false exclusions. The right gives exclusions in the presence of a second origin. The tests cannot infer whether the onset delay is positive.

## Limitations

The [primary](summary.csv) and [follow-up](ellipse_summary.csv) tables report 95% Wilson intervals by stratum as Monte Carlo precision. For example the radial 250/250 detection result at 60° and 240 s has an interval of about 98.5–100%. No field frequency, cross-stratum population or simultaneous coverage is implied. The paired stress versions share noise and geometry. All gauges have valid first picks. No wave interaction, bathymetry, coastal reflections, threshold censoring, missing sensors or extended sources are simulated. Actual tsunami travel times vary spatially [6]. These results show how assumptions about travel geometry and independent origin constraints change an order-based exclusion. They do not support warning decisions or attribution of a real event. A relevant next test would use independently modeled bathymetric travel fields and predeclared pick uncertainty before applying any such test to observed records.

## References

1. [Tsunami Source Inversion Using Tide Gauge and DART Tsunami Waveforms of the 2017 Mexico Earthquake](https://doi.org/10.1007/s00024-017-1760-2).
2. [Ecolocation, a sequence based technique for RF localization in wireless sensor networks](https://doi.org/10.1109/IPSN.2005.1440937).
3. [Multiple Source Localization in Wireless Sensor Networks Based on Time of Arrival Measurement](https://doi.org/10.1109/TSP.2014.2304433).
4. [Event-location problem for elliptical anisotropy](https://doi.org/10.1190/1.9781560803751.ch8).
5. [Distance metric learning for ordinal classification based on triplet constraints](https://doi.org/10.1016/j.knosys.2017.11.022).
6. [NOAA NCEI tsunami information and travel-time maps](https://www.ncei.noaa.gov/products/natural-hazards/tsunamis-earthquakes-volcanoes/tsunamis).

[Reproduction and input provenance](README.md) · [Search record and access gaps](sources.md). Priority remains unresolved.
