# A passive test for monotone bore cooling and why a side hole can defeat it

Mathematical acoustics note · 28 December 2026 · Candidate venue: Acta Acustica

## Abstract

We ask whether changing effective openings distinguishes a warm inlet and cooler distal air from a uniform tuning adjustment. In a lossless cylindrical model the spread between the second passive resonance and three times the first gives a quantitative bound for every monotone 10 K drop confined to 80–450 mm. With 5 mm effective-length uncertainty and specified residual errors, no single one of eight openings guarantees discrimination. A weighted combination of 180 and 600 mm openings leaves at least 0.9268 cent of separation. Continuing the pipe past an open side hole breaks the guarantee. In six of fifteen modeled layouts, a continuous 20 mm transition starting at 80 mm made both selected contrasts compatible with uniform temperature. A laboratory application would require independent calibration of the passive mode ranks, loading and residual errors.

## Question and precedents

Mean temperature can approximate an overall tuning offset [Noreland et al.](https://arxiv.org/abs/1209.3637). In contrast [Debut, Kergomard and Laloë](https://arxiv.org/abs/physics/0309051), §3.4, calculate positive twelfth inharmonicity from specified linear temperature drops by perturbing density. The sign also connects to string eigenvalue inequalities. Our pressure equation (c²p′)′+ω²p=0 in axial distance x becomes p″+ω²c²p=0 in the coordinate ∫dx/c², with mixed boundary conditions. [Gu and Sun](https://doi.org/10.1002/mma.9663) report a lower eigenvalue-ratio bound for a related monotone density class. We treat the sign as prior territory. The proposed contribution is a quantitative bound uniform over a profile class, its use in selecting openings, and a test of how far this simplified model travels. See [search log](sources.md).

## Ideal openings

Set c=343√(T/293.15) m/s and characteristic impedance Z proportional to 1/c, appropriate to an ideal gas of fixed composition and static pressure in a constant-area bore. The same axial profile underlies every opening. Temperature is 303.15 K through 80 mm, drops monotonically to 293.15 K by 450 mm, and remains there. Allow concentrated changes at either limiting position. Total log-impedance rise is G=½ ln(303.15/293.15). The inlet is closed, the selected endpoint is pressure release. For actual length ℓ within 5 mm of nominal L, define

    I = C ln(f₂/(3 f₁)),     C=1200/ln 2,

using the two lowest passive modes at that opening. Uniform temperature gives I=0 at every length. Assume independently bounded additive reporting and model error ±Bⱼ per contrast in either world,

    Bⱼ=.10+C ln((Lⱼ−5)/(Lⱼ−5−.20)) cents,     L in mm.

This represents 0.10 cent reading error plus a residual differential effective-length allowance expressed in cents. It is a stipulated budget after any calibration. It does not follow from a tolerance on the physical location of a tone hole. Measurements of resonance peaks with losses, or played notes involving reeds, require different analysis.

## A profile-independent lower bound

Let s=∫dx/c be travel time, S its value at the opening, and μ the cumulative rise of ln Z. Use real pressure and quadrature volume flow (p,u) with propagation dp=−ωZu ds and du=ωp ds/Z. Let φ be the continuous unwrapped angle of (p,Zu) from the p axis. At the closed end φ=0. Differentiating gives

    dφ = ω ds + ½ sin(2φ) dμ.

For a jump, hold s constant and interpolate linearly in μ. This keeps p,u continuous and scales Zu by the exact impedance ratio. More generally parameterize the completed monotone graph by s+μ after fixing units, so both coordinates are absolutely continuous and the equation holds almost everywhere. Frequency dependence is strictly increasing at S. Indeed ∂φ/∂ω solves a linear equation with forcing ds and coefficient cos(2φ)dμ, giving bounds S exp(±G) at S. The first and second angular eigenfrequencies ω₁,ω₂ occur at phases π/2 and 3π/2.

Write φ₁ for the fundamental and R=3φ₁−φ(3ω₁). The fundamental stays between 0 and π/2. The phase vector field at these boundaries points forward during travel and preserves them through pure jumps. Thus at interior points the fundamental is strictly between them. By the triple-angle identity,

    dR = [2 sin³(2φ₁) + h R] dμ,      |h|≤1,

where h is the divided difference term from replacing sin(6φ₁) by sin(6φ₁−2R). Starting with zero R, integration gives

    R(S) ≥ 2 exp(−G) ∫ sin³(2φ₁) dμ.

This proves strict stretching when the drop has positive mass in the interior. Also ω₁ S≤π/2. The frequency derivative bound gives ω₂−3ω₁ ≥ R(S)/(S exp G). Using ln(1+y)≥y/(1+y) at the resulting lower bound on y=(ω₂−3ω₁)/(3ω₁), whose lower-bound expression is ≤4G/(3π), yields

    I ≥ H ∫ sin³(2φ₁) dμ,    H=C (4/(3π)) exp(−2G)/(1+4G/(3π)).

The integral ends at the actual opening. We extend its integrand by zero farther along the profile.

### Replacing unknown phase by a finite table

Because 0≤sin(2φ₁)≤1, integration from either end gives |2φ₁−π s/S|≤G. For z=x/ℓ, monotone speed and its total ratio imply

    z/(z+exp(G)(1−z)) ≤ s/S ≤ z.

For each 1 mm interval [a,b] within 80–450, set Kⱼ=0 if b≥Lⱼ−5. Otherwise bound 2φ₁ between

    low=max(0,π a/(a+exp(G)(Lⱼ+5−a))−G),
    high=min(π,π b/(Lⱼ−5)+G).

Take Kⱼ=min(sin low,sin high)³. This is valid throughout the bin including any interpolated jump, so atoms may use either adjacent bin. For nonnegative weights w summing to one, the lower contrast over the complete profile exceeds or equals HG times the smallest weighted K across bins. The separation of the two possible observation intervals is at least

    min over bins Σⱼ wⱼ(HG Kⱼ−2Bⱼ).

The factor two allows both models their own errors. A positive result separates the two model classes. A nonpositive bound alone says nothing about actual overlap.

## Design and checks

The [primary plan](protocol.md) maximized this lower bound by linear programming over 180, 240, …, 600 mm. Rounding down to ten-thousandths and assigning the remaining mass to the largest weight leaves 0.2209 at 180 mm and 0.7791 at 600 mm. The [minimum weighted signal](bins.csv) is at least 2.90835 cents, versus a combined allowance of 1.98154 cents. The 0.92682-cent margin exceeds the prespecified 0.25 cent. A second calculation [rechecked the bins at 60 decimal digits](review.md). Optimality pertains to the conservative table. Equal weighting gives a bound of −1.6800 cents and the longest opening alone −0.7012.

For each single length there is actual overlap, allowing different adversarial profiles. A drop at 450 mm is unheard by lengths through 420 mm. For 480 mm that jump produces only 0.0986 cent against 2B=1.6582. At 540 and 600 mm a drop at 80 mm produces 1.0912 and 0.8126 cents against 1.4946 and 1.3641. These nominal-length counterexamples are admissible with length uncertainty. With the two weights held fixed, changing the differential allowance from .20 mm to .10, .30 and .50 mm changes the certified margin to 1.818, .036 and −1.748 cents. The last case lacks a guarantee.

A direct transfer calculation propagated (p,u) across each constant segment by

    [ cos α     −Z sin α ]     α=ω Δx/c.
    [ sin α/Z    cos α   ]

The outlet pressure vanishes at resonance. Bracketing around the ideal travel phases by ±0.43 radians covers the first two roots even for the terminal vent described below, since half the total log-impedance variation is at most (G+ln 2.25)/2. We checked 371 integer jump locations, 37 equal log-impedance increments, and 100 sets of 37 Dirichlet-distributed increments. Each opening could use any of −5, 0 or +5 mm offset in these simulations. The smallest weighted separation after allowances was 1.1630 cents for jumps and 3.4327 cents for the 101 distributed profiles. No tested individual bound failed. Uniform and constant-impedance travel-time controls gave contrasts below 10⁻⁷ cent in magnitude. A reverse jump at 150 mm gave negative contrasts at all eight nominal lengths.

## When the opening is a branch

First, replace the last 22.5 mm of the nominal 7.5 mm-radius bore by a pressure-release vent of length 10 mm and radius 5 mm, without a distal bore. The area ratio 2.25 compensates the leading low-frequency vent inertance. Use the temperature at the junction for the vent. Subtract each cold (293.15 K) contrast from its heated value. The minimum simulated margins are 1.3396 and 3.5104 cents for jumps and distributed profiles.

Then, in the [registered follow-up](branch-plan.md), continue the 7.5 mm-radius bore to a separate pressure release at 620, 640, 660, 680 or 700 mm. Use one side vent at a time at 157.5 or 577.5 mm with radius 4, 5 or 6 mm and length 10 mm. Other holes are flush sealed. The same heated profile extends along the bore. In the cold network select the global ranks among the first ten roots nearest in Hz to the ideal nominal fundamental and third harmonic. Keep ranks fixed under heating. The short opening uses ranks 2 and 5 or 2 and 6, the long one ranks 1 and 2. The reported changes subtract the cold contrast computed at those same ranks. They therefore cancel a uniform speed scaling of the fixed network.

### Counting the modes

Orient three arms toward the lossless junction. Propagate from the two pressure releases and the closed input, obtaining (pᵢ,uᵢ) at the junction. The characteristic determinant is Σᵢ uᵢ ∏ₖ≠ᵢ pₖ. For a trial frequency away from junction pressure zeros, first count the roots on uncoupled arms with zero pressure at the junction. The unwrapped angles give these counts by counting terminal crossings of π/2 modulo π as frequency increases. Then add one if −Σᵢ uᵢ/pᵢ is negative. To see why, the pressure quadratic form for the network at that frequency splits into the zero-junction-value subspace and a one-dimensional solution taking value one there. The cross term vanishes by integration by parts. In the chosen flow orientation the scalar boundary term has sign −Σᵢ uᵢ/pᵢ. The negative index counts modes below the trial frequency. Bisection by count avoids relying on isolated determinant sign changes. Min-max comparison bounds each hot frequency between the cold value and exp(G) times it, since pressure stiffness scales as c² and compressibility stays fixed.

![Predicted bounded separation and numerical jump margins under downstream loading](figure.png)

**Figure 1.** A shows single jumps at nominal openings, location-specific conservative bounds and the overall guarantee for the ideal pipe. B shows three illustrative layouts from the [full comparison](summary.csv). Values below zero fail the positive weighted separation test. The discontinuity at the short junction occurs when a jump passes the point setting the entire vent temperature.

Only the 660 mm bore with 6 mm vent radius retained positive weighted margin on all 371 jumps, minimum 0.281 cent. Across 5,565 layout–jump combinations, 778 weighted margins were nonpositive. In 79 cases **both** individual changes had magnitude ≤2B, so the two-reading uncertainty boxes actually overlap. All 101 distributed profiles passed on all 15 layouts. The largest absolute determinant residual was below 3×10⁻¹⁴. A [separate determinant scan](determinant.txt) agreed on all jump summaries. These deterministic counts are not occurrence probabilities.

### Continuous transitions

Fourteen jump minima occurred at 158 mm, just past the short junction. All two-reading overlaps instead occurred for jumps between 80 and 97 mm. A [targeted third test](smoothing-plan.md) replaced the sharp front with a linear speed transition centered at 158 mm or starting at 80 mm. With constant oriented speed slope m=dc/dx, the state (p,Zu) in travel time has matrix [[0,−ω],[ω,−m]]. Its exponential gives continuous propagation, splitting at the junction and using its actual local speed throughout the vent. Each selected rank's cold-to-hot frequency bracket excluded neighboring ranks. A 128-slab approximation differed by at most .000096 cent in calibrated contrasts.

| Width | Centered at 158 mm, weighted failures / overlaps | Starting at 80 mm, weighted failures / overlaps |
|---|---:|---:|
|10 mm|10 / 0|10 / 4|
|20 mm|8 / 0|10 / 6|
|40 mm|7 / 0|8 / 0|

Each cell covers 15 layouts. For a concrete overlap, the 620 mm bore with 5 mm radius vent and 80–100 mm transition gives short and long changes of 0.8341 and 1.1831 cents, within the respective double allowances 4.1594 and 1.3641. The midpoint of that change vector and zero is a possible common observation. Thus a smooth monotone profile can defeat the same two-opening measurement.

## Limits

The guarantee depends on monotone impedance, common profile under both fingerings, drop location and magnitude, and a quantified residual allowance. Unrestricted end corrections could imitate the signal. Real fingering changes can alter flow and heating. Humidity, composition, bore shape, losses, radiation, alternate resonance choices and reeds can change the interpretation. A cold rank may couple weakly to the inlet. The simplified network cannot represent a full tone-hole lattice. The next empirical test would require passive impedance measurements with controlled temperatures, repeatable endpoint calibration and demonstrated mode visibility. No played pitch, commercial instrument performance or observed temperature is inferred here.
