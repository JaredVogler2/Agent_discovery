# What trip counts can rule out about a bicycle relocation fleet

*Methods draft for consideration in Transportation Research Part C. AI-generated research, pending human review.*

## Abstract

Can public station flows exclude one relocation truck without observing initial inventories? For 534 Chicago stations in June 2018, a one-truck model with 20 bicycle spaces and 120 handlings per hour required at least 544 unexplained unit changes, assuming instantaneous travel. Disjoint time windows attained this bound. A continuous hourly model carrying all station and truck loads gave exactly the same minimum. Both fell below the registered budget of 916 units. With handling slowed to 60 per hour, the two bounds diverged, reaching 3,826 and 3,898. We derive an interval representation that eliminates station prices from the hourly optimization. These conditional results show how handling assumptions and auxiliary storage govern what can be excluded from aggregate demand alone.

## Question and data

[Rebalancing activity](https://doi.org/10.1016/j.jtrangeo.2016.07.003), [routing with inventory constraints](https://doi.org/10.1016/j.ejor.2016.08.029) and [fleet sizing using Markov chains](https://doi.org/10.3390/app14156743) motivate a retrospective question. Given only realized customer endpoint totals, which fleets are impossible even under favorable routing assumptions? We allow unknown starting and ending stocks, omitted stations and a single monthly allowance for deviations. We build on [truncated variation](https://doi.org/10.1016/j.spa.2010.10.005) and level-set decomposition. The proposed contribution is a compressed hourly relaxation and a comparison with an easier window bound. [Prior-work screen and access limits](sources.md).

We queried the City of Chicago [trips](https://data.cityofchicago.org/d/fg6s-gzvg) and [historical station records](https://data.cityofchicago.org/d/eq45-8inv) for June 2018. We counted starts and returns independently at their timestamps over 720 local hours without a clock change. This captures trips crossing month boundaries. Of 574 station IDs in the historical summary, 534 had positive constant total docks, coordinates spanning at most 0.001 degree in each axis, complete capacity and coordinate fields, and records on all 30 dates. There were 9,256 retained docks. Citywide starts and returns numbered 458,419 and 458,295. Retained counts were 398,436 and 398,014. The study used aggregated data only. Total docks are an assumed storage ceiling. Measurements on every date cannot rule out transient changes.

## Model and tests

An ordinary handling transfers one bike between a station and truck. Each truck has Q spaces and at least τ seconds between consecutive handling completions. Travel takes zero time. At any station outside the retained panel trucks can load or unload under the same rate without a stock constraint there. Each unexplained unit change at a retained station costs one exception. A nontruck transfer between two retained stations costs two. Each additional unit change to truck load, including depot operations outside ordinary station handling, also costs one. Exceptions may concentrate anywhere in the month.

The [registered test](protocol.md) predicted that one truck at Q=20, τ=30 seconds would require more than floor(0.001 × 916,714) = 916 exceptions. Directional balance was predicted to strengthen the handling bound. These are scenario choices. There is no estimate of actual Chicago truck capacity, service time or allowance in these data.

**Disjoint windows.** For each station in any hourly interval, replay returns minus starts with stock clamped to [0,C]. Start empty and count spill above C to bound necessary pickups. Negate the input and repeat to bound deliveries. The [proof](compression.md) identifies each result with the greatest sum of excesses over disjoint subintervals. Any feasible history must meet both directional bounds. Sum them separately over retained stations to obtain P and L.

F trucks can complete at most H=3,600 F × window hours / τ ordinary handlings for our rates. Thus at least P+L−H exceptions are necessary. If d exceptions affect truck loads, ordinary pickups exceed ordinary deliveries by at most FQ+d. Hence pickups number at most floor((H+FQ+d)/2). Even allowing d to relax this bound by a full d, total exceptions must reach

    R = max(0, P+L−H, max(P,L)−floor((H+FQ)/2)).

To charge each exception at most once, maximize summed R on disjoint windows. With Z(0)=0, set Z(b)=max over a<b of Z(a)+R(a,b). Gaps cost at least zero. This value also equals the minimum exception count imposing just these window inequalities. Any covering prefix count dominates Z by induction, and the successive differences of Z are nonnegative and cover each window.

**Hourly relaxation.** After the first result, a [registered follow-up](lp-plan.md) asked if the same data with inventories carried forward would exceed 916 or at least improve on the disjoint bound. It uses continuous unit quantities. In each hour let q be signed ordinary station pickups at retained stations and r ordinary net out-of-panel pickups. With d denoting customer net returns, stocks change by d−q+e at stations and by Σq+r+g on the truck. Bound stocks at every hour boundary. Minimize summed absolute values of all e,g subject to Σ|q|+|r| within each hourly handling allowance. Simultaneous fractional transfers and cancellation within hours relax physical constraints.

The [derivation](compression.md) converts each directional interval table into nonnegative mixed differences W. The station contribution to the dual is the sum of each W times the minimum relevant hourly price in that interval. This removes individual station variables from the optimization after preprocessing. Rounded prices and rounded inequality multipliers certify opposite sides of the optimum by integer arithmetic. Independent checks used [backward interval recursion](review.md) and [three-state station prices](price_check.py). Direct and compressed LPs agreed on 174 small cases. Results are deterministic under assumptions rather than statistical estimates.

## Findings

![Disjoint windows and comparison of four exception bounds](windows.png)

A whole-month window required zero exceptions for one truck. The strongest individual window required 77. In hours [472,474), beginning June 20 at 16:00 local time, P=46 and L=207. The truck could deliver at most 130 bikes without exceptions despite room for 240 ordinary handlings. The disjoint handling-only test gave 57 across the month. Including direction raised the result to **544 across 15 windows**. The directional prediction survived. The one-truck exclusion failed. Zero trucks require at least 45,271 exceptions under the baseline station capacities.

| One truck, 20 spaces | Disjoint lower bound | Exact hourly LP minimum |
|---|---:|---:|
| 120 handlings/h, listed docks | 544 | 544 |
| Same rate, 25% extra docks rounded up | 137 | 137 |
| Same rate, doubled docks | 0 | 0 |
| 240 handlings/h, listed docks | 0 | 0 |
| 60 handlings/h, listed docks | 3,826 | 3,898 |

Both follow-up predictions failed in the main case. With 60 handlings per hour, the hourly model added 72 units. Equality of the two bounds is therefore contingent. At the main rate, 543 or fewer exceptions would exclude one truck, while 544 suffice for the hourly relaxation. With 10 and 40 truck spaces, the disjoint requirements were respectively 623 and 404. With a budget of 458 at the main rate the disjoint fleet lower bound is two trucks for 10 or 20 spaces and one for 40. At 916 it is one for all three. At the slower rate it is two for all three. [Full sensitivity grid](minima.csv).

## What remains unidentified

Instantaneous travel, missing within-hour order, unobserved station operations, valet storage, incomplete customer records and flexible monthly exceptions can hide actual resource requirements. Conversely, extra storage beyond the assumed ceiling or faster parallel handling can invalidate an exclusion. Without a credible exception limit, even no trucks can be reconciled by offsetting every station imbalance externally. The calculation cannot recover the actual fleet or establish operational adequacy. A useful next validation would compare the thresholds against independently documented service rates, depot events and auxiliary storage on a different month.
