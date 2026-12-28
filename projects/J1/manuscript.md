# Reporting precision and the sign of changes in a catalog completeness proxy

Research draft · 2026-12-28 UTC · No authorship assigned

## Abstract

The maximum-curvature proxy for earthquake catalog completeness depends on the most populated magnitude bin. We characterize all modal bins compatible with a nearest-hundredth report when the analysis bins have width 0.1. We also compute the fewest individual assignments at bin boundaries needed to reverse a weekly comparison. In 2,000 simulated catalogs with fixed detection, an extra rounding step changed the mode in 18.05% of catalogs. Among five eligible California-region comparisons, three admitted both signs under independent within-cell completions, but **none reversed strictly when switching every tie from upward to downward**. For Napa and Ridgecrest, respectively, at least 5 of 73 and 181 of 1,842 ambiguous records had to move downward from the all-up allocation to reverse a positive difference. These are sensitivity limits on a statistic, not estimates of missed earthquakes.

## 1. Motivation

The maximum-curvature method (MAXC) uses the maximum of the noncumulative frequency–magnitude distribution [1–3]. Short-term catalog incompleteness after an earthquake is a real concern [4]. Reporting precision can also affect inference from magnitude distributions [5]. We distinguish two questions. How often does an additional rounding step alone change the selected peak in a specified synthetic population? Which peak changes between observed weeks can be excluded using only a hypothetical hundredth-resolution constraint?

We report uncorrected MAXC, selecting the smallest magnitude when several bins have maximal count. Adding a common constant to each weekly estimate leaves differences unchanged. A mode need not correspond to a physical detection boundary [6].

## 2. Exact support and minimum changes

For a real magnitude x, define direct index floor(10x+1/2) and stored integer r=floor(100x+1/2). Bin j has center j/10. The half-open storage cell for r intersects exactly one direct bin unless r=10j+5. At that boundary either j or j+1 is possible. This includes negative values under the stated floor convention. Write f_i for fixed counts and b_i for counts shared between bins i and i+1. We allow different true values for different events even when stored reports coincide.

### Feasibility

To test candidate j, assign every incident ambiguous record to j. This maximizes its count without hurting its chance of winning, since moving a record to j decreases another count. Write M for the resulting count. A smaller bin must contain at most M−1 records and a larger bin at most M. Keep fixed counts in place. In increasing order place as many of the remaining records at each boundary as allowed by the lower bin's capacity, carrying the rest into the upper bin. Fail if any capacity is exceeded.

This rule is exact. After processing a boundary no later step can use the bin to its left. Sending extra records right can only reduce available room there. Induction therefore gives the smallest possible incoming load at each step. Conversely a successful assignment itself witnesses feasibility. The problem is related to possible-winner calculations with incomplete preferences [7], here specialized to adjacent bins and deterministic tie-breaking.

### Minimum departures from rounding up

The [follow-up](cost_protocol.md) fixes all boundary records initially in the upper bin. For a candidate winner j no minimum-cost solution sends an event from j to j−1. Undoing that move improves the winner and lowers cost. Enumerate the number q moved from j+1 down to j, which fixes the winning count and every rival cap. Sweep the other bins from right to left. Whenever a count exceeds its cap, exactly that excess must move left unless the available boundary records are insufficient. The move at j+1 is already fixed at q. Reject if more are required. Extra left moves cannot relieve overload farther left, so the minimum is attained by the forced moves and q. Retain the least cost over q. The two weeks have separate records, so for any signed difference we minimize the sum of the two costs over mode pairs producing that difference.

## 3. Verification and data

The [primary plan](protocol.md) specified exhaustive enumeration, simulation and field comparisons. All 19,682 nonempty five-bin configurations with each fixed and shared count in 0..2 were checked against every split of their boundary counts. Support and cost agreed exactly. The two global policies missed an attainable mode in 13,614 configurations. In 4,684 the feasible set had holes. For example, with no fixed records and successive boundary counts (1,0,0,2), modes 0,1,3,4 can win but 2 cannot. These frequencies characterize a combinatorial grid.

For each simulated catalog we proposed x=−log₁₀(U), with U uniform on (0,1], then accepted independently with probability 1/(1+exp(−(x−1)/0.15)). After 1,000 accepted events we compared direct binning against first rounding to hundredths then binning, with upward ties. Both pipelines used exactly the same detections. We repeated this 2,000 times with a fixed seed. This stationary detection curve does not describe any specific network.

We retrieved USGS ComCat earthquake records within 100 km of six fixed California-region anchors during the first and second seven-day periods after the registered start times [8]. These spatial windows do not identify causal aftershocks. There were 32,401 records and ten missing magnitudes, leaving 32,391. We retained all magnitude types for the main comparison. Five pairs met the minimum of 30 usable records in each week. Ferndale had only 23 in week two. The ML-only sensitivity retained Antelope, El Mayor and Ridgecrest. All retained decimal magnitude strings had at most two fractional places. Imposing hundredth storage therefore removed no additional displayed digits. The sensitivity analysis treats the displayed hundredths as possible rounded measurements regardless of their original precision.

## 4. Results

### Fixed detection simulation

The added rounding step changed 361 of 2,000 MAXC estimates, or 18.05% (95% Wilson interval 16.43–19.80% for Monte Carlo uncertainty), exceeding the registered 5% benchmark. Of these, 149 moved downward and 212 upward. The small mean signed change of +0.00325 magnitude units masks larger individual shifts. Every direct estimate lay in its feasible support.

|Shift in magnitude|−0.3|−0.2|−0.1|0|+0.1|+0.2|+0.3|+0.4|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Catalogs|6|40|103|1,639|169|33|9|1|

### Observed comparisons

![Exact attainable weekly differences](support.svg)

Figure 1. Each point is one feasible first-week minus second-week difference in the all-type panel. The gaps between points show why giving only a range can overstate the supported values. Orange denotes the allocation assigning every boundary event upward.

|Sequence|Week 1 / week 2 events|All up|All down|Half even|Both signs feasible?|
|---|---:|---:|---:|---:|---|
|Antelope|1,535 / 858|+0.6|+0.6|+0.6|No|
|El Mayor|7,123 / 2,938|0.0|−0.3|+0.2|Yes|
|Mendocino|427 / 51|−0.3|−0.2|−0.3|No|
|Napa|562 / 259|+0.5|+0.6|+0.6|Yes|
|Ridgecrest|13,379 / 4,978|+0.3|+0.4|+0.4|Yes|

Every observed baseline difference was supported. Three of five pairs allowed strictly opposite signs under independent completions. No all-type pair reversed strictly between common upward and downward policies, so that separate prediction **failed**. El Mayor changed from a tie to a negative difference. Its half-even comparison was positive. Restricting to ML, El Mayor changed from +0.1 under upward ties to −0.1 under downward ties. Two of three ML comparisons admitted both signs. The ML sensitivity cannot rescue the failed all-type prediction.

### How many events must move?

The exploratory follow-up found that reversing Napa's +0.5 to −0.1 requires at least five downward assignments out of 73 boundary events (6.85%, or 0.61% of all 821 records). One witness moves four first-week events at 0.55 to the bin centered on 0.5 and one at 1.05 to 1.0. Ridgecrest requires 181 of 1,842 boundary records (9.83%, or 0.99% of all 18,357). Both satisfy the exploratory one-percent-of-total criterion. At El Mayor, breaking the all-up tie in either direction requires eight of 937 ambiguous records. Moving every boundary record downward, a much larger edit, need not reverse the order. Placement matters.

An [independent support check](review.md) used interval-capacity deficits and replicated the simulation. A [separate integer program](cost-audit.md) matched all 62 minimum costs for eligible differences across both subsets.

## 5. Interpretation and limitations

The simulation isolates a reporting operation under one detection curve. The field exercise establishes logical possibilities conditional on a reporting model. It cannot identify hidden magnitudes, actual rounding conventions, or the cause of a change in completeness. Some records may already be coarser than hundredths. Magnitude types and contributing networks differ across the windows, errors may be correlated, the windows can include unrelated events, and a single network may use a uniform rule. Minimum departures are adversarial counts, not probabilities. No statistical sampling claims are made about the six sequences. Catalog revisions could change the histograms.

An analysis with independently archived higher-resolution magnitudes and documented rounding rules could check whether the vulnerable boundary groups actually change side. Further review of earlier interval-histogram and seismic discretization methods is needed before claiming novelty. Potential venues include *Seismological Research Letters* and *Computers & Geosciences* if the application proves useful.

## References

1. Wiemer and Wyss. [Minimum magnitude of completeness in earthquake catalogs](https://doi.org/10.1785/0119990114).
2. Woessner and Wiemer. [Assessing the quality of earthquake catalogues](https://doi.org/10.1785/0120040007).
3. [SeismoStats, a Python package for statistical seismology](https://arxiv.org/abs/2511.04521). Preprint.
4. Corrado, Herrmann and Marzocchi. [Earthquake magnitude correlations expose short-term catalog incompleteness](https://doi.org/10.1785/0220240277).
5. Stallone and Spassiani. [Correcting exponentiality test for binned earthquake magnitudes](https://arxiv.org/abs/2512.13599). Preprint.
6. Mignan. [Functional shape of the earthquake frequency–magnitude distribution and completeness magnitude](https://doi.org/10.1029/2012JB009347).
7. Xia and Conitzer. [Determining possible and necessary winners given partial orders](https://doi.org/10.1613/jair.3186).
8. U.S. Geological Survey and contributing networks. [ANSS Comprehensive Earthquake Catalog](https://earthquake.usgs.gov/data/comcat/), accessed 2026-12-28 UTC. [Exact requests](inputs/requests.csv).

[Reproduction and data provenance](README.md) · [Search limitations](sources.md)
