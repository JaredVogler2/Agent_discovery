# A reservoir can pass every block-end check while its daily target forces a head shortfall

Methods note for evaluation at *Water Resources Management*. Authors and submission undecided.

## Abstract

For an idealized reservoir with bounded inflows, fixed daily inflow and four constant-release blocks, we compare robust maximum release at block boundaries against the volume feasible at all times. The same delayed inflow minimizes storage simultaneously, eliminating any benefit of adapting to measured inflows for the stipulated one-sided constraints. A single additional time check restores continuous feasibility for a fixed schedule. In 66 of 192 synthetic cases, the endpoint maximum with head-dependent turbine capacity exceeded the continuous maximum by at least 0.02 volume units even when the continuous calculation omitted the turbine limit. The largest difference, 0.473944, has a direct analytic verification. Separately, at a historical Bonneville elevation-difference benchmark, six-hour observations concealed hourly dips on two of 328 passing days in 2024 and four of 286 in 2025 after suppressing floating-point near-ties. These descriptive observations demonstrate temporal aliasing only. The benchmark has no operational status.

## Motivation

Coarse operation models can omit requirements at finer time scales [1]. Variable head, dynamic turbine capacity and hydraulic coupling are established scheduling concerns [2–4]. A low head between reporting times on a particular schedule does not show that the target itself is impossible. A different allocation of the daily volume might avoid the excursion. Our [registered comparison](protocol.md), frozen at 20dd1dd, optimizes both volumes and gives the continuous competitor an advantage by removing its capacity constraint. A positive gap then identifies targets impossible because of head alone. The synthetic model is uncalibrated.

## Reservoir model

One time unit is six hours. In each of four blocks a nonnegative release rate q is constant. Storage is V(t)=V₀+U(t)−Q(t), with cumulative inflow U and release Q. Rate of inflow lies in [a,b] almost everywhere with total I=ad+b(4−d). All quantities other than time are dimensionless. Forebay elevation is √V, tailwater elevation is kq², and head H=√V−kq² must be at least 1. Turbine discharge satisfies q≤C√H. Apply both one-sided limits at changes of q. Equivalently storage must exceed or equal

    B(q) = [ k q² + max(1, q²/C²) ]².

The head-only version uses B₀(q)=(1+k q²)². Both are increasing on the nonnegative axis. We omit upper storage limits, spilling, ramp limits, losses, minimum hourly output and multiday constraints.

**Worst path and adaptation.** For every admissible inflow,

    U(t) ≥ max(at, I−b(4−t)) = U*(t).

The first term follows from inflow to date and the second from the maximum remaining inflow. The path with rate a until d and b thereafter attains both arms. Any fixed schedule feasible for U* works on every path since greater storage cannot hurt these constraints. Conversely any successful adaptive policy must produce an admissible fixed schedule on U*. Replaying that schedule attains the same daily volume on every other path. Thus adaptive and fixed robust maxima coincide. This conclusion depends on the common extremal inflow and the absence of upper bounds on storage.

On U*, storage is linear within every constant-release block except for a possible kink at d. Since B is fixed within the block, testing the ends and that kink suffices. If d is a block boundary the endpoint test is exact. Unknown inflow timing therefore does not require a dense simulation in this model.

## Computing the maximum

Suppose the largest cumulative discharge achievable by the start of block i is R. All smaller nonnegative values are achievable by reducing prior releases. This improves later storage and weakens the required storage floor. For a new rate q, the earlier discharge z must obey

    0 ≤ z ≤ min(R, min over tested t of V₀ + U*(t) − (t−i)q − B(q)).

The next maximum is the largest feasible z+q. Initialize R=0. This recurrence also holds on a uniform rate grid, since reducing earlier rates in single ticks realizes every smaller tick total. Our integer implementation uses 0.001 ticks and rounds the storage floor upward at the exact common denominator of all available volumes. No feasible rate above five is lost. Storage is at most 12 and k≥0.1 implies H<1 at q=5. In the zero-tailwater control turbine capacity alone bounds q by 1.5 times the fourth root of 12, below three. Rounding each continuous release down preserves feasibility and costs less than 0.004 total. Each grid maximum is consequently a lower bound with an upper bound 0.004 higher.

We varied V₀ over 1.5, 2.5, 4, a over 0.1 and 0.4, b over 1.2 and 2, k over 0.1 and 0.4, C over 0.8 and 1.5 and d over 0.5, 1.5, 2.5, 3.5. The sole primary prediction required at least one case where the endpoint maximum with capacity exceeded the continuous head-only maximum by at least 0.02. Counts describe this finite family and are not probabilities.

## Synthetic results

The [integer calculation](grid.csv) certified 64 cases above the threshold, 122 below and six unresolved. Direct enumeration at 0.25 resolution agreed for all three main objectives across all 192 cases. Replacing d by its preceding integer eliminated discrepancies in endpoint versus continuous checks with the same capacity constraints, as did constant and zero inflows. [Separate continuous enclosures](review.md) certified **66 above threshold and 126 below**, with no unresolved cases. The independent method evaluated feasible rational rates for lower bounds, used tangents to concave storage slack for upper bounds and maximized the lower envelope of those lines. Its widest gap bracket was 3.17×10⁻⁸.

The first maximum-gap case in the registered order used (V₀,a,b,k,C,d)=(1.5,0.1,2,0.1,1.5,3.5). On the fine grid its endpoint schedule had rates (0.540,0.027,0,1.050), totaling 1.617. The storage at t=3 and t=4 was 1.233 at both checks. At t=3.5 it fell to 0.758, giving H≈0.760. The [exact witness](witness.csv) also gives a continuously feasible schedule (0.068,0,0,1.075), totaling 1.143. Maximum constant release totaled 0.956. The grid maxima under uniform known inflow and under zero tailwater were 1.826 and 1.600 respectively. Relaxing turbine capacity left the continuous maximum unchanged in this case.

### Direct solution of the three tied cases

The independent enclosures left three candidates for greatest gap. Only V₀ differs. Let q be final-block release and Z daily volume. Endpoints require

    Z ≤ V₀ + min(0.30 + q, 1.35) − B₀(q).

The right side increases until q=1.05 and decreases thereafter, since B₀′(1.05)<1. This is an upper bound even without turbine capacity. The continuous calculation also requires

    Z ≤ V₀ + 0.35 + q/2 − B₀(q)

at t=3.5. This strictly concave bound is maximized at the unique positive root of q³+10q=12.5, approximately 1.11236198. The minimizing storage on the last block occurs at the kink for this rate because 0.1<q<2.

For each optimum choose equal earlier rates (Z−q)/3. For each of the three V₀ values the earlier rate is nonnegative and below C=1.5. The first three blocks share constant inflow 0.1, so their minimum storage is the smaller of the initial value and V₀+0.3−(Z−q). [Rational root bracketing](analytic.py) verifies both endpoints meet their required floor. The final rates are also below C and hence at H≥1 meet the capacity limit. Both upper bounds are attained. With V₀=1.5 the maxima are 1.6173449375 and about 1.1434008253. Increasing V₀ moves both by the same amount. The common gap lies strictly between **0.47394411220 and 0.47394411221**. Any daily target strictly above the smaller maximum through the larger one passes the endpoint test yet forces a shortfall somewhere on the admissible delayed path.

![Synthetic head and historical sampling check](figure.svg)

*Figure 1.* A shows the fine-grid witnesses under U*. Dots include both one-sided limits and the inflow kink. B reports separately observed elevations after rounding that removes numerical ties. Only temporal thinning connects the two panels.

## Historical sampling check

We used [public USACE Bonneville hourly readings](sources.md) of forebay and tailwater elevations in meters, taking their simultaneous difference as a gross-head proxy. A constant vertical datum difference cancels when comparing observations to a benchmark derived the same way. The proxy does not measure turbine net head. The API's US/Pacific metadata accompanies absolute timestamps, which we partitioned into UTC days to avoid varying day length. Require 25 complete hourly pairs including closing midnight. Null or conflicting values, elevations outside [−50,150] m, and quality codes with mask 30 outside {0,2} were excluded. Every observed quality code was zero. Relaxing the quality filter changed nothing. The sole missing pair at 07:00 UTC on 25 April 2023 excluded one day. All 366 days of 2024 and 365 days of 2025 were complete.

From 364 complete days in 2023 pool hours 0–23 and take nearest rank 874 of 8,736 for the 10th percentile. The [calibration](calibration.csv) was frozen at 443fabd before scoring later years. The benchmark is about 17.09928 m. A coarse pass requires the five values at 0,6,12,18,24 hours to meet or exceed it. A hidden dip requires a strict shortfall at an intervening hour. The descriptive prediction was at least one such day per test year.

| Year | Coarse passes | Strict dips as transmitted | Dips after rounding to 1 µm | At least 0.10 m below | Greatest dip |
|---|---:|---:|---:|---:|---:|
| 2024 | 328 | 3 | 2 | 0 | 0.06096 m |
| 2025 | 286 | 6 | 4 | 2 | 0.27432 m |

Three apparent shortfalls, each only 5×10⁻¹⁶ m, reflect decimal conversion near ties. We give greater weight to the rounding sensitivity, specified at calibration. The 1 µm increment removes floating-point differences and implies no such sensor precision. Rounded hidden fractions among passing days were 0.61% and 1.40%. After dropping each calendar month in turn the corresponding counts ranged from 1–2 and 2–4. Requiring 0.10 m instead eliminates the first year's signal. Serial dependence and strong seasonality preclude treating days as independent replications.

With rounding, two endpoints alone missed 3 and 9 days, three-hour readings missed 2 and 1, and a daily mean over hours 0–23 missed 14 and 20 respectively. The daily mean comparison uses the same 25-point minimum and may also miss a low closing midnight. With the 5th percentile the six-hour test missed 0 and 1 days. With the 20th percentile it missed 3 and 10. [All comparisons](observed.csv) are descriptive.

## Interpretation

The strongest result is the distinction between a schedule that fails between samples and an entire target volume that cannot be delivered under the model. The single worst-path reduction depends on the exact daily inflow, pointwise rate bounds, free terminal storage and lower-only constraints. Additional reservoir rules or dynamic tailwater could change it. The observed comparison neither fits these assumptions nor identifies why an elevation changed. Hourly observations can still miss shorter events. Nothing in this analysis establishes a generation limit, safety violation or dispatch recommendation for the observed facility.

## References

1. Harboe. [Including daily constraints in a monthly reservoir operation model for low-flow](https://doi.org/10.1016/0309-1708%2888%2990037-1).
2. Zhang et al. [Refined Scheduling Based on Dynamic Capacity Model for Short-term Hydropower Generation](https://doi.org/10.1007/s11269-022-03352-5).
3. Catalao et al. [Mixed-integer nonlinear programming for head-dependent short-term hydro scheduling](https://doi.org/10.1109/POWERENG.2009.4915204).
4. Su et al. [Short-term generation scheduling of cascade hydropower plants with strong hydraulic coupling and head-dependent prohibited operating zones](https://doi.org/10.1016/j.jhydrol.2020.125556).
