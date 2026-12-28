# Six shadow readings identify an ideal clock but admit half-hour alternatives at micrometre resolution

Methods manuscript for review. [Primary registration](protocol.md), [eccentric extension](eccentric-plan.md), [finite extension](finite-plan.md), [proofs](proof.md), [internal review](review.md) and [replay](README.md).

## Abstract

A shift of clock offset can be absorbed exactly by rotating a tilted shadow dial when the solar orbit is held fixed during the shift. Orbital motion breaks that symmetry. We give a six-observation construction using a single tip of unknown inclination. Three observations and three sidereal repeats provide two projective invariants. Under circular motion they identify the clock modulo half the orbital period. Under a specified range of Kepler motions one invariant is strictly monotone over ±1 hour. Despite exact uniqueness, in 251 of 260 eligible synthetic cases two clocks 30 minutes apart with different poses and tips fit a common set of observations within ±.005 mm per component. A known vertical or a single independently timed shadow greatly increases first-order clock sensitivity.

## Motivation

Ground shadows have long supported geometric calibration, including from [two point trajectories](https://doi.org/10.1109/icpr.2006.347) and [nonvertical objects](https://doi.org/10.1109/icip.2008.4711723). [Solar camera calibration](https://doi.org/10.5194/amt-9-4279-2016) can assume known timestamps. [Image acquisition time](https://doi.org/10.1002/esp.70157) can be inferred from shadow orientation with geographic information. [Geo-temporal recovery](https://doi.org/10.1007/978-3-540-88682-2_25) is a particularly close prior topic and a full-text comparison is outstanding. We examine a specific missing reference. At a known site and date, the dial plane, in-plane orientation, tip position and common timestamp correction are all unknown. The test is whether a deliberate sidereal schedule identifies the correction without a metric reference to vertical. [Search record](sources.md).

## Model and main result

Let the sun's ray be the ecliptic unit vector at longitude L(t), rotated about the first axis through obliquity ε, then about the polar axis through −a−Ωt for known meridian phase a and terrestrial spin Ω. A proper rotation A converts rays into dial axes. The tip (p,q,h), h>0, casts the shadow (p,q)−h(s₁,s₂)/s₃ for ray s in these axes. This is a projective map. If L is fixed under a change in the clock by δ, right multiplication of A by the polar rotation Ωδ gives exactly the same six readings. Visibility may restrict δ.

Observe at times −φ/Ω, 0 and +φ/Ω on the instrument clock, and repeat after M complete sidereal rotations. A common unknown τ converts recorded to physical times. Each pair lies on one rotating ecliptic line in the projective sky. At matched sidereal phase the two rays share a plane even as orbital longitude changes. The intersection angles of that line with the other two are determined by relative spin phases and obliquity. The unknown global polar rotation drops out.

Let the two intersection angles be u,v and the paired longitudes X,Y. Determinants of the four positions on the observed line recover

$$
 Q=\frac{\cos(X+Y-u-v)-\cos(Y-X)\cos(u-v)}{\sin(Y-X)} .
$$

For circular motion L=L₀+nt, the difference Y−X is fixed. Center and later lines supply two independent linear equations in cos(2nτ), sin(2nτ) when .9<cos ε<1, 0<n/Ω<.01, 0<φ<π/2 and the repeat advances longitude by a nonmultiple of π. The resulting half-orbit ambiguity is exact for projective observations. Positive incidence removes alternate half turns after metric pose recovery. Given a unique local time and no vertex coincidences, four points from two pairs give the homography. Its last row and orthogonality then recover p,q,h and A when dial coordinates are metric.

For the [Kepler extension](proof.md), choose the line with larger nominal |sin(X+Y−u−v)| among the center and later lines. With the terrestrial constants below, eccentricity ≤.017, 1≤M≤28 and 15°≤φ≤45°, its derivative in τ keeps one sign and satisfies |Q′|sin(Y−X)/n>.15 throughout ±3600 s. This is a bound in invariant space. Short paired image segments can make extraction of Q highly sensitive to coordinate errors.

## Synthetic tests

The [fixed panel](inputs.csv) used a sidereal day of 86,164 s, orbital period 365.256 solar days of 86,400 s, ε=23.44°, and latitude 35° N. We varied initial longitude in 60° steps, M over 1,14,28, half spacing over 15°,30°,45° and tilt about east over 0°,±12°. The nominal center was at local geometric noon. The tip was (30,−20,100) mm. A circular model and an eccentric model (e=.0167, pericenter longitude 282.94°) each supplied 162 cases. The true correction was +420 s. Require geometric elevation ≥15° and incidence cosine ≥.30 for all six true and polar-compensated rays at the tested alternative. The initial 600 s shift excluded 27 circular and 28 eccentric cases. All remaining cases supported the independently timed anchor at nominal center.

For each shifted clock compare the predicted coordinates against the true coordinates. If their largest absolute component discrepancy is 2r, the midpoint of the two predicted datasets fits each with component error ≤r. This is a deterministic example of ambiguity. It does not describe a measured error distribution. In a follow-up we centered the 600 s coordinate discrepancies by translating the alternative tip and separately fitted 1800 s alternatives by least squares over three additional rotation parameters and the three tip coordinates. The latter had 130 eligible cases in each orbit. We verified the rounded alternatives by independent scalar orbital calculations and Rodrigues rotations.

For local sensitivity, let b be the derivative of the 12 observed coordinates with respect to the clock and J the Jacobian for three rotations and three tip components. Minimize the largest absolute entry of b−Jv by linear programming. The least-squares residual norm divided by the square root of the coordinate count provides a lower bound. Knowing the plumb direction in dial axes restricts rotations to the vertical. A separate control appends the anchor's two coordinates to J and two zeros to b, since this shadow has independent timing. These controls were evaluated separately.

## Results

All 135 eligible circular cases were nondegenerate. Using 70-digit arithmetic, maximum clock error was below 2×10⁻⁵² s and maximum reprojection error below 2×10⁻⁵⁵ mm. These small errors check the implementation against its own ideal geometry. The frozen control produced identical shadows within 5.1×10⁻⁶⁰ mm. All 134 eccentric cases recovered time by bisection within 2×10⁻¹⁶ s. The minimum scaled derivative on the 300 s check grid was .41245.

![Sidereal pairs, fitted local response and finite ambiguity radii](summary.png)

**Figure 1.** A shows circular case 24 with lines through corresponding observations. B shows empirical distributions for the eccentric panel. C ranks the component error radii of thirty-minute alternatives independently in each orbit. Dashed line at 5 µm.

|Quantity|Circular|Kepler|
|---|---:|---:|
|Initial 600 s shift within ±.05 mm at midpoint|134/135|133/134|
|600 s after centering tip, same tolerance|135/135|134/134|
|1800 s fitted within ±.005 mm|126/130|125/130|
|Maximum 1800 s fitted radius, µm|7.285|7.701|
|Median local response, µm/s|.001111|.001079|
|With plumb, µm/s|2.081|2.111|
|With timed anchor, µm/s|3.900|3.898|

All 260 half-hour alternatives fit at ±.05 mm. The two controls increased median local sensitivity by factors above 1,800. A frozen orbital derivative left at most 5.56×10⁻¹⁷ mm/s. The [independent checks](review.md) agreed on the original counts and the 529 saved finite alternatives. The half-hour fits use the same synthetic family in an exploratory follow-up. No population-level significance tests were performed.

## Limitations

These are ideal geocentric rays with uniform rotation. Real timestamp drift, irregular rotation, refraction, parallax, the finite solar disk, penumbra and a poorly located tip can all dominate the inferred tolerances. The six readings must be paired in sidereal time. Repeating at the same civil hour violates that construction. Unknown location would introduce further rotational ambiguity. The controls show a stronger local response but do not certify unique finite-error recovery. A field study should compare independently surveyed orientation and time with photographed, repeated shadow readings and a measured error budget. A methods submission to *Applied Optics* or *Computer Vision and Image Understanding* would require closer comparison with earlier shadow-based calibration and practical validation.
