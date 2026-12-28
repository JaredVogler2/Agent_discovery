# Can three paired radiocarbon dates agree two at a time but exclude a common marine correction?

Methods note for consideration at *Radiocarbon*. Authorship and submission undecided. All sample readings are synthetic.

## Abstract

When a terrestrial calibration reversal yields separated calendar windows, the possible local marine correction ΔR for a coeval marine sample may also be disconnected. We tested whether all pairwise checks can then pass without a single compatible correction. Our primary prediction failed. With ±20 radiocarbon-year laboratory budgets and separate excursions up to the reported age standard deviations on IntCal20 and Marine20, a finite exact calculation proves that each nonempty correction set is an interval for every terrestrial reading from 600 to 11,500 radiocarbon years BP in a fixed calendar window. For strata with separated age supports, pairwise intersection therefore suffices. Under a shared standardized Marine20 error, a deliberately constructed triple gives the opposite result. Reconciling it requires at least 10.49 radiocarbon years of variation in marine errors across dates. The shared model permits at most two. Allowing five calendar years of asynchrony within pairs or increasing the laboratory budget to 25 eliminates the required variation. These calculations identify a sensitivity to curve dependence and sample pairing. They do not estimate regional reservoir changes.

## Question

Local ΔR is measured relative to a marine calibration curve [1–3]. Jones and Nicholls [4] caution against treating a single offset as independently variable between samples. Muzikar and Heaton [5] show how calibration covariance can enter wiggle matching. Here we require **one** ΔR in every comparison. We ask how the allowed variation of the underlying curves changes a deterministic compatibility test. This separates an assumption about common reservoir correction from a different assumption about shared curve uncertainty.

## Data and model

We used the [official tables and documented versions](sources.md) of IntCal20 and Marine20. At calendar age t from 500 through 12,500 cal BP let A,B denote their mean radiocarbon ages and s,r their respective age standard deviations. Interpolate all four columns piecewise linearly. In each stratum terrestrial and marine readings x,m correspond to the same t unless explicitly relaxed. A positive ΔR adds to marine age. Let h denote a laboratory budget per reading. The outer model with scale w requires

    |x − A(t)| ≤ h + w s(t)
    |m − B(t) − ΔR| ≤ h + w r(t).

It admits separate excursions at each date, including combinations unlikely or impossible under correlated errors. We call this the independent envelope to indicate freedom of choice. It makes no stochastic independence or simultaneous confidence statement. Nominal means w=0, retaining h. Our primary choices were h=20 and w=1.

On each common knot segment the two terrestrial inequalities clip t to an interval. There the possible uncorrected marine readings form a connected projection with endpoints given by the minimum lower and maximum upper limits at the clipped ends. Merge touching closed intervals. Reflect the union and translate by m to obtain possible ΔR. Use exact fractions throughout. For strictly separated calendar supports in increasing BP order, any common correction permits choosing the required dates in order.

## Failed prediction and stronger exclusion of the proposed pattern

The [registered primary test](protocol.md), frozen at 7247050 before outcome inspection, sought three synthetic pairs with nominal pairwise overlap widths of at least two radiocarbon years and a robust contradiction under the outer model. Candidate x values ran from 600 through 11,500 in steps of five. We excluded empty nominal projections and outer calendar supports touching the study boundary. The 1,980 eligible readings produced **no disconnected outer projection**. There was no triple to test.

In a [post hoc extension](review.md) the independent checker established this property for every real x in the same range, including boundary-touching supports. At each integer calendar t write I(t) for the permitted x interval and J(t) for the permitted uncorrected marine interval. All knots lie at integer years. Consecutive annual I intervals overlap, verified on the tables. Hence an x feasible between consecutive years belongs to at least one bounding I, since linear interpolation stays in their union. The entire path to that feasible endpoint also satisfies the linear constraints. Its continuously varying marine band joins the endpoint's J.

It suffices to verify that the J intervals at all feasible integer years have connected union whenever nonempty. Sweep the lower and upper I endpoints in x, testing both each event and every open cell where the active set is constant. Include entering years before checking an event and retain exiting years through the check. Sort active J intervals by lower bound, maintaining the largest upper bound reached. No gap occurred in [27,341 tested cells and event points](connect.txt). Every intermediate contribution joins that union. Reflection and translation preserve connectedness.

For any finite collection of such strata, pairwise overlap of nominal sets implies pairwise overlap of the outer intervals. Their largest lower bound cannot exceed their smallest upper bound. With the specified separated calendar supports this supplies an ordered common solution. Additional dependencies, chronological restrictions, smaller error budgets or changed calibration tables need separate checks.

## Follow-up with a common marine perturbation

After the primary failure we [registered a second test](shared-plan.md) at 3246d0d. Retain unrestricted atmospheric excursions up to s, and replace the marine perturbations by one unknown v times r(t), with −1≤v≤1. This is a deliberately strong dependence assumption. For a reference r₀ write D=ΔR+v r₀. Every feasible solution satisfies

    |m − B(t) − D| ≤ h + |r(t) − r₀|.

This larger set lets the differential residual change separately at every t. Exclusion therefore covers every v, beyond a grid check. On a common segment its lower limit is concave and upper limit convex, so projection extrema again occur at clipped endpoints. A strictly constant additive marine bias would be absorbed entirely into ΔR.

We centered the marine reading of a middle stratum on a gap of its enlarged marine projection, rounded to a whole year. Two other readings translated their nominal correction sets to place one maximum near +b and one minimum near −b, with b=5,10,20 and both chronological orientations. The search required strictly ordered disjoint outer calendar supports spanning at most 2,500 years, positive readings and nominal correction sets in [−400,400]. For middle gap (l,u), low anchor outer maximum U, high anchor outer minimum L and minimum nominal pair overlap width W, maximize min(W/2,u−U,L−l). Use each pair's longest overlap component. Score ≥1 passes. Six reference values from 20 to 120 in steps of 20 were allowed. This maximization selects a demonstration and confers no inference about frequency.

## Selected example

For r₀=60 the selected score was 2577/275, about 9.37 radiocarbon years. Calendar supports under the full atmospheric envelope occupied a total span of 343.8 calendar years. Numbered from younger to older, the strata give the following sets, rounded to two decimals.

| Stratum | x | m | Nominal ΔR | Enlarged shared-model D |
|---|---:|---:|---|---|
| 1 | 1040 | 1591 | [−9.75, 63.97] | [−11.31, 67.72] |
| 2 | 1145 | 1723 | [−67.87, −25.52] ∪ [25.93, 122.90] | [−70.70, −20.68] ∪ [20.60, 141.00] |
| 3 | 1260 | 1768 | [−101.50, 9.66] | [−114.60, 10.66] |

The [nominal pair witnesses](witnesses.csv) use ΔR values 44.95 for 1 and 2, −0.046 for 1 and 3, and −46.693 for 2 and 3. Minimum pair overlap was 12033/620 or 19.41 years. Taking convex hulls would accept [−9.75, 9.66]. Even in the enlarged shared model, the overlap [−622/55, 533/50] of the first and third lies wholly in the middle gap (−517/25, 103/5). [Independent annual-segment arithmetic](pair_check.txt) reproduced these intervals. The full independent envelope instead allows ΔR=0 at ordered calendar ages 4626/5, 3152/3 and 5879/5 cal BP.

![Correction intervals under three models](figure.svg)

*Figure 1.* The middle stratum excludes every point of the outlined overlap in A and C. The independent envelope in B bridges its gap.

### Sensitivity

Across the synthetic x grid the [disconnected projection counts](catalog.csv) for independent w=0, ¼, ½, ¾, 1 were 309/1985, 87/1984, 9/1982, 3/1981 and 0/1980. These are counts over designed readings with eligibility assessed separately. For the selected case the independent envelope excluded a common correction at w=0.12 but admitted one at 0.13. None of the 25 combinations of shared atmospheric and marine standardized shifts on a half-step grid from −1 to 1 admitted one. The full independent scale-one case was compatible at each h=10,20,30,40. With both mean curves fixed it was compatible only at 30 and 40 among those budgets.

For an additional check, bound the marine perturbation by a shared standardized component scaled by 1−ρ plus a point-specific residual of magnitude at most ρ r(t). After recentring, the enlarged residual limit is (1−ρ)|r(t)−60|+ρ r(t). The sufficient exclusion held at ρ=0.05 and failed at 0.10. Losing this certificate alone does not prove compatibility. Additional selected controls at reduced atmospheric uncertainty, all grid checks and rational ordered solutions are provided in [the test table](checks.csv). These controls reuse the same curves.

## Minimum variation in marine errors

A [post-selection diagnostic](spread-plan.md) frozen at b415949 asks how strongly the marine errors would have to vary to reconcile the selected dates. For each stratum retain the atmospheric envelope and compute the correction set with marine laboratory error alone. Its unknown value qᵢ must equal ΔR+εᵢ for actual marine error εᵢ. Therefore the range of the q values equals the range of the ε values. For one choice of interval [lᵢ,uᵢ] per stratum, the smallest possible range ignoring chronology and caps is

    max(0, maxᵢ lᵢ − minᵢ uᵢ).

It is necessary by the two extreme intervals and attained by projecting their midpoint onto each interval. Minimize over all component combinations. Recover times and choose ΔR halfway between the extreme chosen q values. If the dates are ordered and |εᵢ|≤r(tᵢ), this certifies sharpness even after imposing the omitted conditions.

For h=20 and contemporaneous pairs the minimum is **787/75 ≈ 10.49 radiocarbon years**. At ΔR=2323/150, errors (0,787/150,−787/150) attain it with ordered calendar ages 126227/135, 3206/3 and 5879/5. Across all feasible dates r varies by only two years. A common standardized perturbation can produce at most that much variation. Only the relative error matters here, despite the much larger uncertainty at individual ages.

| Lab budget per reading | Within-pair calendar allowance | Minimum marine error range |
|---:|---:|---:|
| 20 | 0 | 10.49 |
| 20 | 5 | 0 |
| 25 | 0 | 0 |
| 25 | 5 | 0 |

The [exact witnesses](spread.csv) for all three zero cases use no marine perturbation at all, including the case allowing five calendar years between the two sample ages. Both terrestrial and marine dates remain ordered. Thus a small change in the coevality or laboratory assumption can reverse the conclusion even while retaining the same atmospheric uncertainty.

## Limits and implications

This example exposes a distinction between marginal uncertainty and the change in curve error required across nearby dates. An independently varying envelope can conceal incompatibility under a common error model. A common standardized shift can also impose unrealistic coherence. Neither construction fits the joint posterior of the calibration curves, and the reported sigmas are scales for stress tests. The result suggests checking chronological association and relative calibration uncertainty before interpreting discrepant paired dates as evidence for a varying local correction. The optimized readings cannot support an estimate for any region or an empirical false-positive rate. Further work would require paired observations with justified formation-time constraints and a supported joint uncertainty model.

## References

1. Reimer et al. [The IntCal20 Northern Hemisphere radiocarbon age calibration curve](https://doi.org/10.1017/RDC.2020.41).
2. Heaton et al. [Marine20—the marine radiocarbon age calibration curve](https://doi.org/10.1017/RDC.2020.68).
3. Heaton et al. [A Response to Community Questions on the Marine20 Radiocarbon Age Calibration Curve](https://doi.org/10.1017/RDC.2022.66).
4. Jones & Nicholls. [Reservoir Offset Models for Radiocarbon Calibration](https://doi.org/10.1017/S0033822200031684).
5. Muzikar & Heaton. [Wiggle Matching with Correlations](https://doi.org/10.1017/RDC.2021.106).
