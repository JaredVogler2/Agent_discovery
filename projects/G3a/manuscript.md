# Ten missing days can reverse the sign of a dry-spell trend even when annual wet-day counts are known

Research draft · 2026-12-28 UTC · No author designation

## Abstract

A yearly count of wet days determines how many omitted observations were wet, but their timing can affect the longest dry spell. We derive sharp bounds on annual maximum dry-run length and its fitted linear slope with known annual counts. We removed ten specified dispersed observations per year from 175 complete station-years at six US airports in 1991–2020. At all six, both slope signs were attainable under the retained counts. A specified ten-day block left no sign ambiguity. A follow-up compared all 365 calendar origins, balancing which dates were removed. Dispersed masks admitted both signs at 212–365 origins per station, compared with 0–58 for clustered masks. These are worst-case results for artificial omissions on selected records. They give neither probabilities of sign errors nor evidence of changes in drought risk.

## 1. Question

Semper et al. [5] have already linked lost trace observations to changes in dry-spell trend classifications across matched archives. Our narrower question concerns the bounds implied by a surviving annual count when omissions differ in their timing.

Daily precipitation indices often use a 1 mm threshold. Both incomplete records and the convention for runs crossing reporting periods matter [1–3]. Methods for infilling rainfall [4] can provide candidate completions. Here we ask which conclusions survive **every** binary completion if the total number of wet days per year is correct. This addresses a favorable information scenario where a summary survives the loss of daily observations. We do not assume summaries are normally available for incomplete records.

## 2. Exact bounds

Fix a calendar year with known wet and dry days and u missing days of which k must be wet. A wet day has at least 1 mm precipitation. A dry spell is a consecutive run of other days within the year. Its maximum length is zero in an entirely wet year.

**Upper endpoint.** A feasible dry run contains no known wet day and at most u−k missing dates. Conversely any such interval can be made dry because k missing dates remain available outside it. Its longest possible length can be found in one scan. Reset at each wet day and move the left endpoint forward whenever the missing-day budget is exceeded.

**Lower endpoint.** For a candidate cap L, every window of L+1 days devoid of known wet observations must contain a missing date assigned wet. Scan by increasing window end. Whenever such a window is uncovered, choose its rightmost missing date. If there is none, the cap is impossible. Given an optimal solution agreeing with previous choices, its mark in the first uncovered window can be moved to this rightmost date without losing coverage. Earlier windows remain covered by the previous choices or known wet observations. Every later window containing the displaced mark also contains its replacement, since its end is at least the current window end. This establishes minimality by induction. If the greedy count is at most k, add arbitrary further wet assignments until exactly k. Extra wet dates cannot increase the maximum dry run. Feasibility is monotone in L, giving a binary search with linear work per trial, or O(n log n) time for n days. Both bounds have explicit completions.

**Trend.** For retained years y with mean year ȳ, the coefficient of each annual length in the fitted slope with intercept in days per decade is

$$w_y=10(y-\bar y)/\sum_t(t-\bar y)^2.$$

For the lower slope, choose the smallest length at positive weights and the largest at negative weights. Reverse those choices for the upper slope. Any value works at zero weight. Since calendar years have no shared constraints these joint endpoint schedules exist. No continuity of the attainable set between the endpoints is required. Without annual counts, all missing days wet and all missing days dry attain each year's two extrema.

## 3. Data and design

We chose major airports across contrasting US settings by geography and record accessibility before inspecting daily values. NOAA GHCN-Daily [1,2] supplied 1991–2020 records. The [protocol](protocol.md) specified complete-year inclusion, nonnegative daily precipitation, blank quality flags, present source codes and measurement flags blank, A through G or trace. Trace counted as dry. We retained leap days. Dallas FAA lacked qualifying observations in 1997, 1998 and 2001, and Seattle–Tacoma in 1998 and 2005. Excluding these five years left 63,923 days. An [independent check](source-audit.md) of the alternate NOAA CSV distribution matched all annual inputs. The two distributions describe the same observations.

For each complete year we retained the wet count and hid ten observations on zero-based dates 17+36j for j=0,…,9. The solver received the visible sequence and remaining wet count. Complete daily placements were used to validate the output. Additional masks hid days 177–186, thirty dates 5+12j for j=0,…,29, or only day 177. A threshold sensitivity repeated the primary design at 0.1 mm. Comparisons are deterministic. There is no sampling model or hypothesis test.

The observed contrast between primary and clustered masks motivated a separate [sensitivity plan](phase_protocol.md) on the same panel. For each origin p=0,…,364, select (p+dj) modulo 365 for j=0,…,9 at strides d=1 and 36. Only mask offsets wrap. Runs never wrap. In both designs each of the first 365 dates is hidden exactly ten times, and day 366 stays visible. The same offsets apply each year. This balances marginal exposure across origins while retaining different arrangements of dates. The follow-up reuses observations and two tested origins.

## 4. Results

For the primary dispersed mask, the bounds admit positive and negative slopes at every airport. The annual count narrowed the slope range at four stations. At Phoenix it reduced the range width from 57.50 to 12.47 days per decade. At Seattle–Tacoma and JFK it left both endpoints unchanged.

|Airport|Years|Complete slope|Fixed-count lower|Fixed-count upper|Width without count|Width with count|
|---|---:|---:|---:|---:|---:|---:|
|Miami|30|−0.46|−1.80|2.44|4.52|4.25|
|Dallas FAA|27|−2.63|−4.86|0.76|8.24|5.62|
|Minneapolis–St Paul|30|1.59|−1.71|2.32|4.15|4.02|
|Phoenix|30|3.84|−1.32|11.16|57.50|12.47|
|Seattle–Tacoma|28|2.87|−5.07|7.63|12.71|12.71|
|New York JFK|30|−1.08|−2.61|1.48|4.08|4.08|

Table 1. Days per decade, rounded separately. [Exact values](trends.csv) retain year spacing after exclusions. The complete slopes describe the analyzed series without any artificial omissions.

With the ten consecutive dates at the registered origin, no airport admitted both signs. All six did so with thirty dispersed omissions. At 0.1 mm five of six primary intervals admitted both signs, with JFK the exception. The single missing date was fully determined by the count at every station.

![Number of calendar origins admitting both signs under clustered versus dispersed ten-day gaps](origins.svg)

Figure 1. Follow-up comparison of the two fixed-count designs over 365 calendar origins per station. The same calendar dates occur equally often across both designs. Counts are exact, with heavily overlapping masks.

|Airport|Mean width clustered|Mean width dispersed|Ambiguous clustered origins excluding splits, out of 356|
|---|---:|---:|---:|
|Miami|0.41|4.01|56|
|Dallas FAA|0.45|6.78|0|
|Minneapolis–St Paul|0.43|2.75|0|
|Phoenix|0.46|15.29|0|
|Seattle–Tacoma|0.43|10.97|0|
|New York JFK|0.54|2.22|4|

Table 2. Mean width in days per decade over all origins, plus a check excluding the nine clustered origins whose block crosses the offset boundary. [Exact means and counts](phase_summary.csv). At each station the dispersed design produced greater mean width and more origins admitting both signs. Dispersed omissions did not always obscure the sign. At Minneapolis–St Paul, for example, 153 of 365 origins did not admit both signs.

### Verification

Across 113,176 annual inputs through length nine, exact endpoints agreed with 349,524 explicit completions. Slope bounds agreed with exhaustive optimization for 157,464 triples of short years. Each generated witness attained its endpoint. All held-out truths were covered. An [independent reviewer](review.md) used dynamic programming on gaps between successive wet days, checking all 875 annual cases and 30 trend rows of the original designs, including both endpoint schedules. The follow-up reproduced both original ten-date results. A post hoc [separate calculation](origin_audit.py) verified all 4,380 station, design and origin comparisons by enumerating wet assignments within gaps between observed wet days and combining them by total hidden wet count.

## 5. Interpretation and limitations

Dispersed missing dates can intersect different dry runs and allow wet assignments to move between separated seasons. A single gap confines those changes to one neighborhood. This is a plausible mechanism for the observed contrast, not a theorem that more dispersed gaps always produce wider bounds. The sensitivity analysis controls marginal date frequency, leaving differences in joint exposure and the annual number of hidden wet days. Real losses may occur during adverse weather, instrumentation failures or station moves. Our masks were imposed mechanically and the oracle counts came from the very observations being masked. No external totals were verified.

The six airports form a convenience panel. Complete-year selection and potential inhomogeneity limit trend interpretation. The signs refer to fitted slopes on these retained records. A change of threshold, period, run boundary convention or usable station set changes the question. The ranges express identification uncertainty only. They exclude stochastic climate variability, measurement uncertainty and uncertainty about the annual total. No claim about the prevalence of sign reversal in historical climate archives follows.

The strongest candidate contribution is the balanced calendar comparison linked to exact endpoints. The algorithm combines elementary interval covering and linear optimization. A decisive extension would test naturally incomplete years against independently preserved counts and redundant observations. *International Journal of Climatology* or *Climate Services* could be considered after broader novelty review and validation.

## References and availability

1. Menne et al. [GHCN-Daily, Version 3](https://doi.org/10.7289/V5D21VHZ). Six US airport stations, 1991–2020, accessed 2026-12-28 UTC. Full dataset citation in [reproduction notes](README.md).
2. Menne et al. [An overview of the Global Historical Climatology Network-Daily Database](https://doi.org/10.1175/JTECH-D-11-00103.1).
3. Pacific Climate Impacts Consortium. [climdex.pcic precipitation index definitions](https://github.com/pacificclimate/climdex.pcic/blob/master/R/precipitation_indices.R). The CDD function allows spells to span years by default.
4. [Infilling missing precipitation records – A comparison of a new copula-based method with other techniques](https://doi.org/10.1016/j.jhydrol.2014.08.025).
5. Semper et al. [Sensitivity of Consecutive-Dry-Day Trends to Trace Loss in Matched Precipitation Archives](https://doi.org/10.1002/joc.70597). International Journal of Climatology (2026).

See [source comparisons](sources.md), [archived inputs](inputs/years.csv), [annual schedules](annual.csv) and [reproduction instructions](README.md).
