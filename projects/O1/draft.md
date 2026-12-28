# How much acceleration can three uncertain positions miss?

Technical note for review. A possible venue is *Geoscientific Model Development* for the computational application or *Journal of Approximation Theory* for a mathematical version after priority review. Authorship unassigned.

## Abstract

Suppose a trajectory must pass through a sequence of scalar position intervals. Each triple has a sharp lower bound on its peak absolute acceleration. The strongest triple bound T may use a different choice of positions from every other triple. We prove that the minimum A for a single continuously moving trajectory through all intervals satisfies T≤A≤2T, with sharp factor two. We apply rational certificates to western North Pacific cyclone latitudes from two reporting agencies. Using the envelope of their estimates plus 0.05° on either side, 52 of 86 runs in 2016–2019 and 39 of 65 in reserved 2020–2023 seasons required A above 0.20° per (6 h)². In three runs A exceeded T by both 0.05° per (6 h)² and 20%. Wider position scenarios retained none of those large differences. The results quantify what the supplied intervals imply and cannot establish the actual motion of a cyclone center.

## Motivation

Track acceleration is used in studies of cyclone interactions and recurvature [1,2]. Best-track reports have substantial position uncertainty and interagency differences [3–5]. A second difference computed at three fixes may reflect the reporting grid itself. A more conservative calculation lets all three positions vary within plausible bounds. Even a search over all triples can miss the requirement that one trajectory must meet all observations with compatible positions and velocities.

For exact prescribed values the sharp factor two is classical. Shvartsman [6, Theorem 7.3] credits Favard's 1940 work. General finiteness principles also exist for selecting smooth functions from convex sets [7]. Here each triple chooses its own values from line intervals, and the quantity constrained is a homogeneous second derivative bound. A direct use of the exact-value theorem after selecting one value at every time leaves open whether those simultaneous choices introduce further loss. We give an interval argument and a way to measure the difference in reported tracks.

## Theory

At times tᵢ, in strictly increasing order, let position xᵢ lie in [lᵢ,uᵢ]. Require an absolutely continuous velocity. A is the least essential supremum of absolute acceleration with initial velocity free. For i<j<k consider twice the difference of the adjacent secant velocities divided by tₖ−tᵢ. Its possible values form a closed interval because the expression is linear in the three positions. Its distance from zero is the minimum possible peak acceleration on that triple. The expression averages acceleration under a triangular weight of unit mass and a quadratic interpolant attains the bound. Let T be the largest such minimum.

**Theorem.** For any finite collection of at least three bounded position intervals, T≤A≤2T. The factor two cannot be improved even with equal positive interval widths on a regular grid.

The lower inequality follows from the triple calculation. For the upper inequality form linear combinations of the adjacent triangular weights. For any such function f the slope jumps μᵢ, after extending f by zero outside the time span, satisfy

    ∫ f x″ = Σ μᵢ xᵢ.

Minimizing the right side separately in each box and dividing by ∫|f| gives a lower bound on A. Convex separation gives a maximizing combination when A>0. At equality an optimal trajectory takes acceleration A sign(f) almost everywhere with f≠0 and attains the chosen interval endpoints for each nonzero μᵢ.

After a possible sign change, take a positive absolute peak of f at a downward kink. Find the nearest upward kink on either side. Between them f is concave. It is positive on the inner half of each side because neither endpoint is below the negative peak magnitude. The triangular weight through these three knots assigns three quarters of its mass to these half intervals. Thus its acceleration average is at least A/2. The two outer positions are at their lower endpoints and the middle at its upper endpoint. No other choice in those three boxes can give a smaller average. This proves T≥A/2.

Alternating centers +1 and −1 with radius ρ<1 give T=4(1−ρ). Alternating signed weights on n−2 consecutive unit tents give A/T≥2(n−2)/(n−1). The [full proof](proof.md) includes attainment and sharpness.

## Computation and data

On the unit grid let J use adjacent triples alone and let E minimize the maximum absolute second difference over one simultaneous choice of positions. Then J≤T≤E≤A. The gap E−T detects the cost of sharing positions. A−E detects the additional cost of compatible velocity between observations. A general long tent is a convex combination of adjacent unit tents.

We solved linear programs using m constant acceleration pieces per observation interval. The restricted optimum Aₘ obeys (1−1/m²)Aₘ≤A≤Aₘ. The loss in the dual absolute integral can occur only on a cell crossing zero, and is at most 1/m² of the unit interval's contribution. Starting at m=8, we doubled the resolution up to 64 when a decision remained open. Rounded dual multipliers provide exact lower bounds. We repaired rounded controls to match the selected positions and used their actual maxima as upper bounds. All reported brackets passed the registered tolerance of 2% of the upper endpoint plus 10⁻⁵. A separate calculation using displacement and velocity constraints checked the main results [8].

The NOAA IBTrACS v04r01 western Pacific file [9,10] provides agency fields and interpolation flags. From 2016–2023 we used main tracks, basin WP, at 00, 06, 12 and 18 UTC with original positions from JMA Tokyo and JTWC_WP. Tokyo grades 3–5 selected tropical storms through typhoons. For each SID we took the longest uninterrupted qualifying six-hour run of at least nine positions, breaking ties by earliest start. We analyzed 2016–2019 first and saved results before the reserved seasons.

We used latitude alone, with no longitude projection. One unit of time is six hours. All acceleration numbers below are in degrees of latitude per (6 h)². A value of 0.20 corresponds to a change of about 3.7 km/h in meridional speed over six hours at constant acceleration. The main interval spanned the two agency latitudes with an additional 0.05° on either side. This accepts either reported position with nominal half-tenth rounding as well as intermediate positions. Alternative intervals were each agency's own ±0.05° and the joint envelope plus 0.20° or 0.40°. Agency differences and uncertainties extend beyond reporting precision [3–5,9]. No scenario has a confidence interpretation.

The [protocol](protocol.md) predicted at least one main run per block with A>0.20 and at least one with A−T>0.05 and A>1.20T together. We also assessed A−E>0.05. For the largest certified lower A−T per block, we dropped each position constraint in turn while retaining elapsed times.

## Results

The two blocks contained 135 and 108 archive SIDs. The selected 86 and 65 runs contributed 1,867 and 1,483 paired fixes. All qualifying agency latitudes lay on the nominal tenth-degree grid. The two rounding intervals touched or overlapped at 1,262 of 1,867 and 1,054 of 1,483 paired fixes. Just one development run and no reserved run had overlap throughout. Requiring both rounding intervals simultaneously would therefore exclude nearly every run.

The synthetic linear and quadratic controls recovered zero and unit peak acceleration. Alternating centers gave the predicted strict separation at every registered length of at least five for radii zero and one quarter. The 64-position lower ratios exceeded 1.96 in both scenarios. Unit radius admitted a zero trajectory.

| Position scenario | A>0.20 | Both material criteria | A−E>0.05 |
|---|---:|---:|---:|
| Combined plus 0.05° | 52 / 39 | 2 / 1 | 1 / 1 |
| Tokyo ±0.05° | 77 / 60 | 8 / 8 | 19 / 16 |
| JTWC ±0.05° | 76 / 60 | 5 / 6 | 10 / 18 |
| Combined plus 0.20° | 23 / 16 | 0 / 0 | 0 / 0 |
| Combined plus 0.40° | 9 / 3 | 0 / 0 | 0 / 0 |

*Counts are development / reserved, with denominators 86 / 65. The material criteria require both an absolute increase above 0.05 and a relative increase above 20% compared with T.*

Both main predictions held in each block. The first pass left 21 strict 0.20 decisions open across 755 run-scenario combinations, including eight main decisions. A [subsequent exact feasibility test](endpoints.md) constructed trajectories attaining exactly 0.20 in all 21 cases. Each also had T=0.20. None can count as a strict exceedance. The other decisions were already conclusive. The [independent review](control-review.md) found matching selections, triplet scores and overlapping continuous and discrete bounds for all 151 main runs. Its direct integrator also checked every boundary trajectory.

![Whole-track lower bounds against strongest triple and decomposition of four illustrative differences](figure.svg)

**Figure 1.** Panel A shows all main runs, with coincident points superposed. The diagonal is equality. Panel B separates E−T from the additional A−E for the three material cases and the reserved run with the largest certified absolute gap. Short end bars mark the certified interval for A−T. Dark portions use exact discrete optima for these four cases. Plotting a lower bound above the diagonal certifies a difference. Proximity to the diagonal alone cannot establish equality.

T exceeded J in 59 development and 39 reserved runs. In the main scenario the certified continuous lower bound exceeded T in 33 and 24 runs. The largest main A in development was bracketed between 0.90 and 0.900001 across runs. In replication the largest was between 1.2043 and 1.2098 for Chanthu (2021). A large A need not mean a large difference from T.

| Run | J | T | E | A bracket, outward rounded |
|---|---:|---:|---:|---:|
| Bailu 2019 | 0.40 | 13/30 | 0.60 | [0.6019, 0.6032] |
| Hagibis 2019 | 0.50 | 0.50 | 0.50 | [0.6632, 0.6667] |
| Meari 2022 | 0.40 | 0.40 | 0.40 | [0.4725, 0.4751] |
| Doksuri 2023 | 0.30 | 0.30 | 0.35 | [0.3635, 0.3642] |

Bailu's gap arose primarily from choosing one set of positions for all constraints. Hagibis demonstrated the cost of a compatible continuous velocity even with no increase from shared positions alone. In the reserved seasons Meari had the largest lower absolute gap but fell below the 20% condition. Doksuri met both conditions. Neither single-agency scenario retained the Doksuri material classification. Relative comparisons can reverse because both A and T change with the boxes.

For Bailu, 15 of 18 single deletions retained both material criteria. Across deletions A−T lay within [0,0.1718]. For Meari none of 12 deletions met both criteria and the range was within [0,0.0751]. These are enclosures over deletions. Neither test reselected a run after deleting a position.

## Interpretation and limitations

The mathematical factor two explains the most a complete scalar trajectory can require beyond the strongest triple under interval uncertainty. The selected examples were well below this limit. The strongest lesson for this archive is the effect of relaxing the position boxes. A substantial number of tracks still required nontrivial acceleration under broader assumptions. The stricter prediction about exceeding the strongest triple materially depended on the choice of uncertainty range.

The main outer envelope lets the latent center switch between agency estimates over time. Persistent error, common sources and within-agency smoothing can violate the interpretation of independent box choices as realistic paths. Conversely the center can fall outside both estimated positions by more than the chosen allowance. The two agency series are not independent replications. Position flags exclude IBTrACS-interpolated fixes but cannot establish agency observation methods. Only continuous scalar velocity is imposed. No bound on speed, physical steering model or location on the sphere beyond latitude was used. The units do not represent wind acceleration, full vector acceleration, or change of translational speed.

The seasons were separated by design. Dependence within years, selection of long jointly covered runs, maxima across many storms and sensitivity to individual fixes preclude interpreting these counts as calibrated population risks or trends. The study offers a deterministic consistency test. A useful next step is replication under externally estimated, temporally correlated position errors and a comparison with independent center observations.

## Availability and references

[Analysis and reproduction guide](README.md), [mathematical details](proof.md) and [prior-work search](sources.md). The sharp result for exact values is established prior work. Further comparison with smooth selection and optimal recovery literature is necessary before claiming priority for the interval extension.

1. Aiyyer and Wade. [Acceleration of tropical cyclones as a proxy for extratropical interactions](https://doi.org/10.5194/wcd-2-1051-2021).
2. Chan and Chan. [Tropical cyclone recurvature](https://doi.org/10.1002/2016GL070352).
3. Torn and Snyder. [Uncertainty of Tropical Cyclone Best-Track Information](https://doi.org/10.1175/WAF-D-11-00085.1).
4. Park. [Spatiotemporal Consistency Analysis of KMA, JMA, and JTWC Tropical Cyclone Track Records](https://doi.org/10.9798/kosham.2026.26.5.415).
5. Schreck et al. [The Impact of Best Track Discrepancies on Global Tropical Cyclone Climatologies using IBTrACS](https://doi.org/10.1175/MWR-D-14-00021.1).
6. Shvartsman. [Extension criteria for homogeneous Sobolev spaces of functions of one variable](https://arxiv.org/abs/1812.00817), §7. Cites Favard, *Sur l’interpolation*, 1940.
7. [Finiteness Principles for Smooth Selection](https://doi.org/10.1007/s00039-016-0366-7).
8. Supplementary [control-envelope audit and independent formulas](control-review.md).
9. Gahtan, J., K. R. Knapp, C. J. Schreck III, H. J. Diamond, J. P. Kossin and M. C. Kruk (2024). [IBTrACS Project, Version 4.01](https://doi.org/10.25921/82ty-9e16), NOAA NCEI. Western Pacific file, seasons 2016–2023, agency latitudes and accompanying metadata. Accessed 2026-12-28. [Technical documentation](https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/doc/IBTrACS_version4r01_Technical_Details.pdf).
10. Knapp et al. [The International Best Track Archive for Climate Stewardship](https://doi.org/10.1175/2009BAMS2755.1).
