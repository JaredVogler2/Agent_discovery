# When cancellation losses reverse carrier delay comparisons on shared US routes

*Research note for review · 2026-12-28 · possible venue: Journal of Air Transport Management*

## Abstract

An airline can have shorter delays on completed flights and greater loss across scheduled flights once cancellations count. How often does the preferred carrier change, and how sensitive is the answer to disruption timing and loss assumptions? We compared eight US reporting carriers on matched directed airport routes in 2024. Assigning a six-hour loss to each cancellation reversed eight of 28 pairwise comparisons of capped positive arrival delay. Every reversal survived removal of any single route. Only two survived deletion of any one month. Two different pairs retained their reversals under arbitrary three- to twelve-hour cancellation losses shared within each route-month. Allowing relative cell weights from 0.75 to 1.25 as well defeated every pair's uniform reversal. These comparisons describe sensitivity of flight-based summaries. The data cannot identify passenger welfare or rebooking time.

## Motivation

[Bratu and Barnhart (2005)](https://doi.org/10.2514/atcq.13.1.1) studied passenger delays using bookings and operations. [Wang et al. (2008)](https://doi.org/10.3141/2052-09) compared flight delays against estimated trip delays including cancellations on 1,030 routes. [Barnhart, Fearing and Vaze (2014)](https://doi.org/10.1287/opre.2014.1268) modeled passenger travel and reaccommodation. These studies explain why a completed-flight average alone can mislead. Here we ask a narrower question amenable to publicly reported counts. Holding the observed route-month mix common between two carriers, how sensitive is the order of their losses to the cost assigned to a cancellation? Deletion checks address concentration of influence. Varying losses within cells addresses uncertainty in the comparison's definition. These can yield different conclusions even on identical data.

## Data and methods

We [registered](protocol.md) the year, carriers, inclusion rules, comparisons and predictions before examining flight records. We expected at least one reversal and separately at least one reversal surviving every single month and directed-route omission. The source was [BTS Reporting Carrier On-Time Performance](https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGJ). Of 7,079,061 scheduled records, 1,949,883 were outside AA, AS, B6, DL, F9, NK, UA and WN. Removing 12,672 diversions left 5,049,478 completions and 67,028 cancellations. No retained-carrier records needed exclusion for invalid flags or missing required delays. [Audit](audit.csv) and [manifest](manifest.csv) document the monthly releases.

Each pair shared only directed airport-code route-months with at least 20 eligible flights and 10 completions per carrier. We weighted each such cell equally, requiring at least 100 cells, ten directed routes and all twelve months. A minimum of ten pairs was required. All 28 pairs qualified, with 132–2,065 cells and 22–270 routes per pair.

For completed count O, cancelled count C and summed positive arrival minutes S after capping each at 180, compare S/O with

$$
L(\lambda) = \frac{S+\lambda C}{O+C}
           = S/O + \frac{C}{O+C}(\lambda-S/O).
$$

A cancellation receives a hypothetical equivalent-minute loss λ. Zero loss still changes the denominator. For each cell j take the first carrier minus the second. Write the conditional difference as dⱼ and the scheduled difference as aⱼ + bⱼλ, where bⱼ is the cancellation-rate difference. A reversal requires strictly opposite average signs. At a common λ the scheduled contrast crosses zero at −Σaⱼ/Σbⱼ if Σbⱼ is nonzero. We compared λ = 360 with the conditional baseline, then retained the original matched panel apart from each omitted month or route.

We also allowed λⱼ anywhere from 180 to 720, common to both carriers within cell j. For each scheduled difference the two endpoints give the exact minimum and maximum because the function is affine. Let these be lⱼ and hⱼ. Allowing common relative weights wⱼ from 0.75 to 1.25 gives the minimum weighted sum

$$
\sum_j \min(0.75l_j,1.25l_j)
$$

and the analogous maximum with hⱼ. Each minimum is attainable because cell choices are independent and weights are positive. Dividing by Σwⱼ preserves sign. Apply the same test with both endpoints equal to dⱼ for the conditional contrast. Uniform reversal requires the conditional minimum positive and scheduled maximum negative, or vice versa. Different optimizing weights pose no problem because each sign must hold for every setting. Continuity over this connected region excludes switching orientation without a tie. Bounds assess deterministic scenarios and supply no probability distribution.

We computed exact integer signs using a common multiple of all denominators. Direct enumeration verified the sign bounds for 4,096 synthetic two-cell profiles. A separate [blind aggregate review](review.md) reconstructed the panels and conclusions using fractions. Neither check validates individual BTS records.

## Results

![Pairwise differences among the eight primary reversals](figure.svg)

*Figure 1. Each row uses its own common route-month panel. Orange ranges allow cancellation losses to vary by cell with equal weights. The last column lists months whose omission defeats the six-hour reversal.*

[Eight pairs](primary.csv) changed order with no ties. All eight survived every single route omission. Only B6–NK and UA–WN survived all month omissions as well, supporting both predictions. Removing January defeated five other reversals and removing July defeated DL–WN. For B6–NK the conditional difference was +1.39 minutes and the scheduled difference was −2.00 at six hours. For UA–WN these differences were −0.84 and +1.32. Yet their respective scheduled differences ranged over [−8.31, +2.50] and [−1.47, +5.24] under heterogeneous penalties.

Only AS–B6 and AS–WN reversed for all cell penalties at equal weights. For example, AS–B6 moved from −2.44 to +8.66 at six hours and its scheduled range was [+1.25, +21.85]. Omitting January moved the six-hour contrast to −1.76 while the conditional difference remained negative. Allowing both weights and penalties to vary left **no** uniform reversal among the 28 pairs. For comparison, when a single penalty applied everywhere the only scheduled differences crossing zero within the specified range were DL–WN at 241.2 minutes and B6–UA at 482.4. No aggregate contrast was flat or tied at either endpoint.

### Other definitions and local comparisons

- [Six-hour scheduled departure bands](band.csv) with at least five flights and three completions per side retained all 28 comparisons. Seven of the original eight reversed, dropping DL–WN. None survived all individual omissions. This stratification changes cell eligibility and effective route weights as well as time matching.
- Uncapped positive delay retained six of the original reversals, losing DL–WN and UA–WN. Only AS–B6 reversed when comparing conditional arrival lateness of at least 15 minutes against the scheduled probability of cancellation or such lateness. These controls had no ties.
- Across [2,089 pair-by-route comparisons](routes.csv) with at least nine eligible months, 296 reversed without ties, 66 survived all penalties at equal weights and five survived the joint region. Their panels are listed below. AS–UA and DL–UA share the same UA flights on SEA to IAD.

| Carrier pair | Directed route | Months | Conditional minutes | Six-hour scenario minutes |
|---|---|---:|---:|---:|
| AS–UA | SEA → IAD | 12 | +2.33 | −8.31 |
| AS–WN | SAN → HNL | 12 | −2.04 | +10.02 |
| AS–WN | SJC → SEA | 12 | −2.40 | +7.40 |
| DL–UA | SEA → IAD | 12 | +4.14 | −12.23 |
| UA–WN | TUS → DEN | 10 | +0.63 | −1.64 |

**Exploratory follow-up.** After identifying these five cases we repeated the joint test omitting one month at a time within each route. January had the most combined cancellations in each. Omitting January defeated uniform reversal in all five, even with the remaining months held fixed as the panel. For instance, on SEA to IAD, 24 of the 39 combined AS and UA cancellations occurred in January. This [additional analysis](route_sensitivity.csv) identifies sensitivity to one period. It cannot attribute a cause or establish that every nominal reversal disappeared.

## Interpretation and limits

Deleting a month and varying cancellation loss address different vulnerabilities. In this panel the pairs passing each check were disjoint. A report showing only a single penalty alongside a leave-one-out check could therefore imply unwarranted stability. Reporting a conditional contrast, a scheduled contrast and the range of penalties across which the ordering holds would make the trade-off explicit.

These are descriptive counts over a fixed population. The 28 comparisons and thousands of route panels share flights, so their counts cannot be read as independent replications. We used no significance tests and report the entire prespecified family. Multiple opportunities to find an example and the post hoc January observation both argue for a separate year before generalization.

Equal cell weighting gives relatively small schedules considerable influence. Frequency restrictions exclude thin or severely disrupted service and each pair covers a different network. Even within routes, schedules, weather exposures, connection structures and service priorities vary. Excluding diversions may remove substantial disruptions differentially. The penalty, cap and weight ranges express scenarios without validating rebooking costs, load factors or how customers value time. A carrier-specific recovery model could yield different rankings. The [BTS reporting measure](https://www.bts.gov/explore-topics-and-geography/topics/airline-time-performance-and-causes-flight-delays), a passenger journey measure and this matched flight contrast answer different questions. These data support neither a national league table nor causal statements about carrier quality.

[Reproduction and data definitions](README.md) · [Literature, citation trail and search limitations](sources.md) · [Registered design](protocol.md)
