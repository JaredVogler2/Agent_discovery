# What can twelve collectors establish about low-quarter sprinkler uniformity?

*Methods draft for potential review at Irrigation Science. AI-assisted research. No authorship or submission decision.*

## Abstract

A catch-can survey may predict adequate irrigation even when another spray profile with the same volume and measurements would fail a uniformity threshold. We construct such an alternative and derive a sufficient condition that excludes it. For a 12 m radial sprinkler on a periodic square lattice, twelve disks repeated at three radii admit a profile with distribution uniformity (DU) below 0.777 despite reproducing every nominal cone reading. Twelve staggered radii guarantee at least 0.841 under the same radial slope constraint. A single ray at those radii carries the same information. With an unknown first angular harmonic, an alternative arrangement using ten radial stations and two additional collectors guarantees at least 0.808 under a stringent error and shape model, whereas disks anywhere on a single ray miss an admissible transverse perturbation giving DU below 0.797. These are bounds for synthetic measurements and specified profile classes. Physical performance remains untested.

## Motivation

Collector spacing affects estimates of Christiansen uniformity [1]. Diameter, test duration and collector placement influence measured patterns [2,3]. Distribution uniformity highlights the dry portion of the application area [4]. Interpolating between sampled radii is common [5]. The question here is whether **every** profile consistent with the measurements, a known discharge and a stated regularity constraint gives the same threshold decision. A favorable interpolant by itself cannot answer that question.

## Design and methods

An isolated test head produces a continuous nonnegative radial depth f, zero beyond 12 m, with absolute slope bounded in the Lipschitz sense by 0.18 normalized depth units/m. Its total volume is 48π in normalized depth times square metres. Identical heads on an infinite square lattice of pitch 12 m give a periodic depth field of mean π/3. At any interior point of one lattice square only the four corners can contribute. DU is the mean depth over the least-watered quarter by continuous area divided by π/3. The threshold 0.80 serves as a decision example. No standard or agronomic requirement is inferred.

Each isolated-head reading is an area average over a disk of radius 0.10 m. We take as observations the exact averages of the reference cone (1−r/12)₊, then widen them by a prescribed absolute tolerance in sensitivity analyses. This fixes one observation vector. Universal statements concern the set of profiles compatible with it.

Our [primary plan](protocol.md) compares four rays holding three cans apiece. R4 repeats radii 2, 6 and 10 m on all four. R2 offsets them by −1 m on two rays and +1 m on two. S uses four offsets −1.5, −0.5, 0.5 and 1.5 m, forming twelve distinct radii. Controls put these same radii on one ray, or sample midpoints in cumulative disk area. No model of independent averaging benefit from replicates is assumed.

For each measured disk, a lower bound at any radius follows from its average minus a slope penalty times the expected absolute radial separation. We bound this expectation by a convex chord and bounds on mean radial distance. Take the maximum of the resulting lower functions and zero. The periodic superposition of this envelope bounds all admissible fields pointwise. Its bottom quarter therefore gives a lower DU certificate with the known denominator. The [derivation](proof.md) covers finite apertures, continuous area and integer rounding.

To find contrary examples, we alternatively optimize piecewise linear profiles with 0.1 m knots over low-quarter masks and update the masks. We constrain the profile to the reference cone over each entire observed radial interval. We check all final spline constraints and volume in rational arithmetic. Search finds witnesses without claiming global optimality. For spatial integration we use 4096² equal-area pixels and bound the field variation over each by a Lipschitz guard. The coarser 512² calculation is a control. The decision endpoints below are the padded bounds.

## Radial findings

The reference DU lies in [0.949113, 0.950496]. R4 admits an alternative in [0.773926, 0.776913]. The two profiles have exactly equal volume and identical depth throughout each aperture. Even a perfect collector at each chosen location could give the same readings on opposite sides of 0.80. R2 admits a witness in [0.832292, 0.835280], below S's guarantee. Its threshold verdict remains unresolved. With an extra nonincreasing constraint the R4 witness is in [0.843833, 0.846820], leaving its verdict unresolved as well.

![The missed radial oscillation and the modeled square fields with and without a transverse lobe](evidence.png)

**Figure 1.** A, gold bands mark all measured radial intervals of R4. B, overlapping fields over 12 m × 12 m lattice squares use a common scale. The red horizontal line marks the sampling direction. Disks centered on the line have identical isolated-head readings in the two cases by reflection symmetry.

| One change to primary assumptions | R4 | R2 | S and identical one-ray radii | Equal-area |
|---|---:|---:|---:|---:|
| None | .466619 | .723913 | .841683 | .771538 |
| ±.005 reading error | .454002 | .710471 | .828852 | .759442 |
| Slope .12 | .751439 | .863560 | .909176 | .843133 |
| Slope .24 | .282976 | .606377 | .778399 | .703112 |
| Disk radius .05 m | .467324 | .724637 | .843051 | .774871 |
| Point observations | .467546 | .724812 | .843369 | .775841 |
| Monotone profile | .670352 | .813240 | .887858 | .874054 |

**Table 1.** Sufficient lower bounds. S exceeds R2's primary bound by 0.117770, above the prespecified 0.05 difference. Both primary separation predictions and the ±0.005 prediction hold. Bounds below 0.80 are inconclusive on their own. Point observations and smaller apertures correspond to separate reference readings. These controls cannot estimate real collection errors.

## Directional transfer

After the radial results, a [second plan](angle-plan.md) asked whether a change of azimuth can matter when symmetry is relaxed. Empirical wind-distortion models exist [6]. We use a restricted first harmonic to isolate the information gained from multiple directions. All heads now share

    F(r,θ)=f(r)+b h(r) cos(θ−φ) ≥ 0.

Here f retains the radial assumptions. The direction φ and amplitude b≥0 are unknown. Modulation h ranges from zero to one, vanishes at the origin and cutoff, has Lipschitz constant at most 0.5/m and reaches one somewhere in [2,4] m. The radial slope constraint applies to the angular mean f. The harmonic integrates to zero, preserving discharge.

![The shared station at three metres belongs to the line and the group of three collectors](layout.png)

**Figure 2.** Layout T places ten disks in one direction with two extra disks completing a triplet at radius 3 m. Sizes of symbols are illustrative.

The triplet's reading range controls b because the first-harmonic projections at 120° spacing span at least 1.5 and each disk samples close to the assumed peak. At absolute tolerance ε this gives b≤4ε/(3×0.45×0.999). Apply the ten-radius certificate with extra allowance for the possible harmonic, then deduct its field penalty. The primary result at ε=0.0005 is DU≥0.808305. With exact readings the ten-radius radial bound and T both give 0.817547. At ε=0.001 and 0.005 the initial bounds are 0.799040 and 0.724605. An explicitly post hoc geometric refinement gives 0.800213 and 0.730471 respectively. The first of these barely crosses the threshold. Allowing a peak as far as 5 m removes the positive pointwise guarantee on modulation used in the proof, leaving only a trivial bound by this method.

A single ray misses a transverse sine perturbation with b=0.66 and triangular h supported on [0,6] m, peaking at 3 m. This pattern remains nonnegative, with identical disk averages and volume. For any ray direction, a sector of radius 6 m and opening 2 radians occupies one quarter of the cell after periodic wrapping. Orienting it toward the negative lobe gives DU≤0.796895 by the [sector inequality](proof.md). For the horizontal ray a separate grid enclosure gives [0.696385, 0.698807]. A [second calculation](review.md) confirms the separation with different constants. The distinction between radial and directional models depends on the assumed angular class.

## Scope and next tests

All outcomes are deterministic. No sampling probabilities or estimates of how often irrigation fails follow from the comparisons. Twelve cans hold measurement count fixed. Labor, pressure fluctuations and placement costs may differ. Exact volume is essential to the stated normalization. Edge losses, terrain, varying head orientation, changing winds, asymmetric splash and repeatability are outside the model. The primary directional tolerance is only 0.005 mm at a 10 mm central depth. Real errors could readily exceed it. A three-sample ring also confounds higher harmonics. A physical test should first establish whether the regularity and angular conditions are plausible using independent dense measurements and repeat runs, then compare conditional predictions with withheld fields. No physical advantage is established.

## References and materials

1. [Effect of Catch-Can Spacing on Calculation of Sprinkler Irrigation Application Uniformity](https://doi.org/10.1002/clen.201800130).
2. [Collector Size and Test Duration Effects on Sprinkler Water Distribution Measurement](https://doi.org/10.13031/2013.30744).
3. [Catch can size and spacing for grid sprinkler systems](https://doi.org/10.33899/rengj.2021.130619.01116).
4. [Relational analysis of Christiansen uniformity and distribution uniformity](https://doi.org/10.1002/ird.2837).
5. [Evaluation of Sprinkler Irrigation Uniformity by Double Interpolation Using Cubic Splines](https://doi.org/10.13031/2013.23424).
6. [Simulation of Wind-Distorted Sprinkler Patterns](https://doi.org/10.1061/%28ASCE%290733-9437%281991%29117%3A2%28285%29).

[Source screening](sources.md), [reproducible synthetic inputs and outputs](README.md) and [design discussion](disclosure.md) accompany this draft. Novelty is provisional.
