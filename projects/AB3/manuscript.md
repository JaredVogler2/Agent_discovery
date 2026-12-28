# Pairwise gauge agreement can conceal incompatible calibration of rainfall erosivity

*Methods draft for consideration at Atmospheric Measurement Techniques. No submission or authorship decision.*

## Abstract

Can a separate gauge establish which rain event has higher kinetic energy times peak 30-minute intensity (EI30)? We bound this ratio under size-dependent multiplicative corrections shared across events. Peak windows may move. A one-sided partition and search of cell edges yields sharp bounds, while even a fixed-peak example reverses between vertices. In 1,000 simulated pairs, ±5% gauge intervals resolve 154 of 266 orders ambiguous under a shared loss model alone. Time-varying losses yield false strict orders. We separately compare 20 eligible summer days at Jülich in 2024. Five disdrometer totals exceed the gauge by over 10%, rendering 85 of 190 comparisons infeasible under a loss-only model at that tolerance. With bidirectional corrections, every pair can be calibrated within 18.04%, yet a common calibration requires 21.0033%. Four days certify this threshold. The gap persists after deleting any one day. These findings concern model compatibility and rankings of fixed windows, without field truth for erosion or drop capture.

## Question and precedents

Optical instrument choice affects inferred energy–intensity relations [1]. Wind can also bias the reference gauge [2]. Combining gauges and disdrometer moments has a calibration precedent [3]. These facts motivate asking which orderings survive *all* corrections compatible with an independent total, and whether compatibility for each comparison supports applying one calibration to the record. A uniform multiplier preserves each event's observed peak timing and size mix by construction. A size-dependent correction need preserve neither.

Global optimization already treats products of linear fractions [4,5]. Set membership estimation and minimax fitting are established [6]. Our contribution is a specialized reduction for EI30 with moving peaks, a physically constrained example exposing a vertex shortcut, and a field diagnostic showing different verdicts at single-day, pair and pooled scales. Priority remains uncertain [7].

## Methods

A five-minute spectrum contributes water depth h in mm and specific energy v²/2 J/kg for each velocity v in m/s. One mm is taken as one kg/m². Sum h by class to form total vector d and sum hv²/2 to form energy vector e. Each six-bin rolling depth vector multiplied by two gives a rate vector w in mm/h. For positive class multipliers x the score is

    S(x) = (e·x) max_w (w·x).

Converting J/m² to MJ/ha multiplies by 0.01 and cancels in ratios. We do not impose RUSLE event-selection rules or estimate annual erosivity. The baseline has 1 ≤ xᵢ ≤ 2. With gauge g and half-width δ add |d·x/g − 1| ≤ δ. This deterministic tolerance is a fraction of the gauge reading. It can absorb multiple errors. Corrections are fixed within an event. The shared model requires the same vector for both events. Independent corrections allow separate choices in their respective boxes. Empty regions cannot resolve an order. Strict rankings require a lower ratio above 1+10⁻⁸ or an upper ratio below 1−10⁻⁸.

For the minimum S_A/S_B clip the feasible polytope by each possible A peak. Within that cell minimize over B windows separately. For any fixed window pair, fixing the energy ratio cuts a linear slice on which the remaining objective is linear fractional. A minimizer can therefore be chosen on a cell edge or vertex. A quadratic derivative numerator suffices on each edge. Swap events for the upper endpoint. The [proof and implementation details](proof.md) include a fixed-peak example in which the two endpoint ratios exceed one but an interior ratio equals 750/751. Independent bounds combine separate score extrema.

![An interior crossing between two apparently safe vertices, counts of strict rankings in simulation, and paired versus pooled tolerances after deleting each field day](diagnostic.png)

**Figure 1.** A uses the two-band constructed example. B uses stable losses and ±5% gauges where shown. C uses bidirectional corrections with the primary velocity filter. Each point omits one of the 20 dates. Dashed lines give the full-sample thresholds.

### Registered simulation

Two-hour events comprise 24 independent gamma depths with event-scale lognormal variation and three-class Dirichlet composition varying around a random event mean. Specific energies are 2, 8 and 32 J/kg. One hidden multiplier vector drawn uniformly on the box divides all true depths for both events. Gauges are centered on exact totals, a favorable calibration scenario. A violation control draws independent multipliers by time, class and event. [Protocol and distributions](protocol.md) were fixed before generation. The primary prediction was that gauges would resolve ≥10% of shared-model ambiguities and sharing would resolve at least one order missed by independent gauge constraints. Only the primary conditional simulated proportion gets a 95% Wilson interval. Other comparisons are descriptive.

### Field data and analysis stages

The [field plan](field-plan.md) selected ACTRIS Cloudnet Jülich Observatory for Cloud Evolution (JOYCE) OTT HydroMet Pluvio2 and Parsivel2 products [8] for June–August 2024. July 1 was reserved for metadata inspection. Of 91 dates, two lacked paired products, eight failed gauge quality criteria and 61 fell below 2 mm by gauge. Twenty passed. We required ≥1,420 valid records per instrument, near-midnight coverage and no gaps above five minutes with one second allowance. Gauge depths are differences of last and first cumulative readings. Spectra use recorded times rounded to 0.01 s to absorb floating representation, in UTC five-minute intervals. Missing spectra add zero. The products share published coordinates but exact separation is unknown.

Spherical volumes divided by reported effective area yield observed water depth. Retain diameters 0.25–6 mm with speeds within ±50% of 9.65−10.3 exp(−0.6 D) m/s for D in mm. Energy uses measured bin speeds. Diameter bands divide at 1 and 2 mm. We also apply a ±30% screen. These are analysis choices, with no local wind adjustment. Daily windows avoid data-dependent boundaries but can combine or split storms. We predicted >10% infeasibility at ±10% gauge tolerance and at least one gain over shared ungauged corrections.

After the pair analysis we [registered a follow-up](pool-plan.md) minimizing max_i |d_i·x/g_i−1| by linear programming over all days and subsets. For three calibration variables, Helly's theorem guarantees at most four days suffice to witness the pooled optimum. Indeed, below that optimum the box-intersected day slabs have empty intersection, witnessed by at most four of them. A fixed such subset recurs along a subsequence approaching the optimum because the collection is finite. We compared the worst pair against all days and repeated after each date deletion. These overlapping pairs are dependent. We make no inferential tests on their counts.

## Results

### Simulation

The four stable-model strict counts were 257 independent, 679 independent with gauges, 734 shared and 888 shared with gauges. Sharing settled 209 additional comparisons under gauge constraints. Gauges settled 154/266 shared-model ambiguities (57.9%, Wilson 51.9–63.7%). At ±1%, ±10% and ±20% the shared counts were 965, 837 and 796. Every stable interval contained its true score ratio. Raw and uniform gauge-scaled point estimates misordered 29 and 10 pairs. These point estimates always choose an order and therefore do not have the same coverage target as interval decisions.

Under varying losses, shared ±5% calibration was infeasible three times. Of 997 feasible intervals, 132 missed the true ratio and three of 882 strict orders were wrong. Shared ungauged corrections gave two wrong orders out of 722 strict decisions. Independent gauged corrections yielded 668 strict decisions and no missed truth in this panel. Raw and scaled estimates respectively misordered 24 and 20 pairs. Even nearly universal gauge feasibility cannot confirm the assumptions.

### Daily comparisons at Jülich

Under the primary screen, five days already violate the upper ±10% gauge limit before any loss adjustment.

| 2024 date | Gauge mm | Filtered optical mm | Excess |
|---|---:|---:|---:|
| Jun 30 | 11.040 | 12.844 | 16.34% |
| Jul 3 | 2.070 | 2.279 | 10.11% |
| Jul 16 | 2.270 | 2.860 | 26.01% |
| Aug 13 | 2.660 | 3.636 | 36.71% |
| Aug 24 | 2.320 | 2.870 | 23.69% |

These five dates explain **all 85** excluded pairs. The 15 remaining days yield 105 feasible pairs. Of these, 90 have strict shared ungauged orders and 101 have strict shared gauged orders, a gain of 11/15 among the remaining ambiguities. Across single-day deletions, 38.6–46.8% of pairs were infeasible, with 7–11 gains resolving 66.7–84.6% of feasible ambiguities. For June 21 divided by July 15 the raw ratio was 1.1245, the uniform gauge-scaled ratio 0.9741 and the shared gauged interval [1.0379, 1.1706]. This discrepancy is conditional on the model.

| Velocity tolerance | Box | Gauge width | Independent empty / strict | Shared empty / strict | Newly strict vs shared ungauged |
|---|---|---:|---:|---:|---:|
| 50% | Loss only | 5% | 112 / 68 | 113 / 75 | 9 |
| 50% | Loss only | 10% | 85 / 92 | 85 / 101 | 11 |
| 50% | Loss only | 20% | 54 / 116 | 54 / 128 | 7 |
| 50% | Two-sided | 10% | 0 / 147 | 16 / 163 | 15 |
| 30% | Loss only | 5% | 70 / 107 | 80 / 105 | 10 |
| 30% | Loss only | 10% | 70 / 105 | 70 / 112 | 7 |
| 30% | Loss only | 20% | 19 / 137 | 19 / 158 | 8 |
| 30% | Two-sided | 10% | 0 / 149 | 16 / 162 | 12 |

Each row covers 190 pairs. Ungauged independent/shared strict counts were 97/164 at 50% and 99/164 at 30%. Each gauged row excludes different pairs. The two-sided box [2/3,4/3] admits excess as well as loss. At 10% every day individually fits that box yet 16 pairs fail, in contrast with the explanation by individual excesses in the primary model.

### A calibration that works for every pair separately can fail on the record

The loss-only pooled tolerance is 36.706% at x=(1,1,1), forced by August 13 alone. With the two-sided box, the worst pair needs 18.0311% and all days require 21.0033%. Thus, for example, at 20% every pair has some compatible calibration yet a single common calibration cannot fit. The largest threshold among all 1,140 triples was 20.8725% (descriptive result from the witness search). The gap between all days and worst pair was 2.9722 percentage points, exceeding the predicted half point, and remained 0.7833–2.9722 points across all 20 single-day deletions.

The optimum is x≈(1.28736, 0.78366, 0.91210). At this point June 18 and July 10 are low by 21.0033%, July 2 and August 13 high by the same fraction. Write A for these four class-depth rows normalized by their gauges. The signed weights in date order (June 18, July 2, July 10, August 13) are approximately (0.26127, −0.04457, 0.34375, −0.35041). Their exact counterparts on independently rounded inputs have cᵀA=0. Hence any calibration must incur maximum discrepancy at least |sum c|/sum |c|, attained here. The [independent determinant calculation](certificate.txt) agrees within 10⁻¹⁰ with the full-precision LP. Nonzero minors make each active triple independent. Dropping one active day allows a small improving perturbation for the remaining active rows, with every other constraint still slack. All four dates are essential.

At ±30% velocity filtering, the loss-only threshold falls to 29.6120%. The two-sided threshold falls to 19.9964%, just below 20%, with three supporting dates (June 18, July 10 and August 13). The worst pair needs 16.5657%. The pooled gap remains >0.5 points in all deletions. Thus the pooled gap persists while a binary decision at exactly 20% changes.

## Interpretation and limitations

Pair-specific intervals answer what can be said if that pair alone shares a correction. A long record can contradict the same assumption even when every pair passes. For a common instrument calibration, check the entire panel before interpreting pairwise results collectively. A least-required tolerance measures model conflict. It does not estimate gauge accuracy.

One summer at one observatory, selected by gauge depth and completeness, cannot separate wind, splash, sampling area, clock alignment, gauge deadband, mixed precipitation, missing periods or size migration. The simulation has independent draws, ideal centered totals and deliberately simple speeds. Its violation control shows why a feasible fit need not recover the true ranking. Both boxes are scenarios. Stationary size corrections cannot represent every distortion and uniform day-based thresholds can amplify small absolute errors on light days. Repeating with synchronized redundant gauges, local wind and predefined storm boundaries would test the physical interpretation.

## Sources and verification

1. [Impact of Disdrometer Types on Rainfall Erosivity Estimation](https://doi.org/10.3390/w12040963).
2. [Adjustment of 1 min rain gauge time series using co-located drop size distribution and wind speed measurements](https://doi.org/10.5194/amt-16-4155-2023).
3. [In Situ Disdrometer Calibration Using Multiple DSD Moments](https://arxiv.org/abs/1406.1223).
4. [Konno and Yamashita, minimizing sums and products of linear fractional functions over a polytope](https://doi.org/10.1002/%28SICI%291520-6750%28199908%2946%3A5%3C583%3A%3AAID-NAV8%3E3.0.CO%3B2-5).
5. [Cambini and D’Inverno, rank-two programs involving linear fractional functions](https://doi.org/10.1007/s10203-024-00444-2).
6. [On model error modeling in set membership identification](https://doi.org/10.1016/S1474-6670%2817%2939745-8).
7. [Search log](sources.md), [independent computational review](review.md) and [reproduction instructions](README.md). This is AI-assisted research pending external review.
8. We acknowledge ACTRIS Cloudnet and the [JOYCE, Jülich](https://cloudnet.fmi.fi/api/sites/juelich) instrument teams for providing the disdrometer and gauge data. The [manifest](cloudnet.csv) lists the source identifiers and checksums. We filtered, aggregated and analyzed their measurements as detailed above.
