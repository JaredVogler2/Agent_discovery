# Weekday balance leaves particulate contrasts sensitive to the sampling calendar

Research note for review • atmospheric monitoring • 2026-12-28 UTC

## Abstract

Can a change from six-day to three-day sampling alter a weekday minus weekend PM₂.₅ contrast on an unchanged record? We applied nested US EPA calendars to 2,656 site-years of daily summaries in complete 42-day blocks. Each named weekday had equal representation under each schedule. The contrast changed sign in 417 of 1,897 site-years in 2021–23 and 159 of 759 in 2024. We predicted that periodic timing would increase mean squared changes relative to random nested sampling matched by block and weekday in both panels. This prediction failed. Observed to expected ratios were 0.994 and 1.706. In retrospective analysis, two Wyoming sites contributed 86% of the 2024 net excess. Sharing random dates across sites more than doubled the benchmark standard deviation in each panel. These conditional calculations illustrate the practical importance of reporting date alignment and site influence. They do not measure the effect of historical changes to monitoring operations.

## Motivation

Sparse observations can miss pollution events. [Rumburg et al.](https://doi.org/10.1016/S1352-2310(00)00554-9) address sampling-frequency error, and [Kim et al.](https://doi.org/10.1038/jes.2013.28) showed sensitivity of Denver health analyses to third-day schedules and examined resampling. [Weekday–weekend comparisons](https://doi.org/10.1016/j.atmosenv.2008.02.001) can inform source studies. What sampling error persists when every day of the week has exactly equal representation? We isolate a nested change in cadence, holding the underlying series and weekday counts fixed relative to a random benchmark. An episode spanning a few days could produce correlated errors across sites using the same calendar. That shared uncertainty is lost if each monitor receives independent random dates.

## Records and comparison

We used US EPA [AirData](https://aqs.epa.gov/aqsweb/airdata/download_files.html) daily parameter 88101 summaries in the contiguous states and DC, 2021 through 2024. We retained local-condition PM25 24-hour 2012 summaries derived from continuous sampling, including flagged events. The qualifying duration was 24-HR BLK AVG. Companion hourly summaries lacked this standard label. The 75% observation filter applied to daily summary coverage. An [independent audit](panel-review.md) found two retained site-days with fewer than 18 reported hours. For each site-year the occurrence code with most complete blocks was retained, breaking ties toward the lower numeric code. We required at least four complete blocks among eight consecutive 42-day blocks beginning January 1. Valid negative measurements remained. The remainder of the year was omitted. The [protocol](protocol.md) preceded concentration extraction. Development outcomes were archived before scoring 2024.

For each site-year compute D as Monday–Friday mean minus weekend mean in µg/m³. Each [EPA calendar](https://www.epa.gov/amtic/sampling-schedule-calendar) has a January six-day anchor (4, 5, 6 and 1 respectively). We sample every sixth or third day congruent to this anchor. Each complete block covers six weeks and each cadence is coprime to seven. Thus each named weekday contributes exactly one or two observations. D₃ is the average of D₆ and its counterpart shifted by three days. With Δ = D₃ − D₆, shifting the starting date by three days reverses Δ and preserves Δ². Three successive offsets therefore exhaust the squared-change cases.

The benchmark randomly chooses an ordered pair of distinct dates from the six available in each block and named weekday, independently across strata. It uses the first for the sparse schedule and both for the denser one. For b blocks and weekday weight w equal to 1/5 Monday–Friday or −1/2 Saturday–Sunday, the stratum contributes w times the second minus first concentration divided by 2b. The expected squared pair difference equals twice the six-value sample variance s² with divisor five. Hence the expected Δ² equals Σ w²s²/(2b²), summing strata. We predicted R = ΣΔ² / ΣEΔ² > 1 both pooled over 2021–23 and in withheld 2024. Positive lag-three covariance might inflate the periodic result because the schedule difference alternates signs while day weights three days apart have negative average product. Other lags, seasonality and isolated spikes compete with that mechanism.

## Results

|Period|Site-years|RMS Δ|Balanced RMS|R|Strict sign reversal|Absolute change ≥1|
|---|---:|---:|---:|---:|---:|---:|
|2021|587|1.608|1.697|0.898|120|250|
|2022|635|1.301|1.169|1.238|142|184|
|2023|675|1.572|1.600|0.965|155|319|
|2021–23|1,897|1.499|1.503|0.994|417|753|
|2024|759|1.345|1.030|1.706|159|177|

RMS values are in µg/m³. The benchmark takes the square root after averaging the expectations. The large 2024 ratio coincided with smaller absolute RMS changes than in 2021–23. The denser calendar better approximated the full daily contrast in aggregate. Root mean squared errors dropped from 1.682 to 0.978 for development and from 1.431 to 0.799 for 2024. A strict reversal can occur near zero. The count of changes of at least 1 µg/m³ is a separate scale diagnostic. An [independent implementation](review.md) reproduced both primary ratios. Requiring 18 observed hours on every day and reselecting monitors moved the development ratio to 0.996 and left the holdout unchanged.

![Ratios comparing EPA schedule differences with the matched benchmark and two windows of high Sheridan County values](figure.svg)

**Figure 1.** A compares the same calendars after capping at 35 µg/m³ or deleting all blocks intersecting each site's largest local episode. An episode joins days above 35 with gaps between exceedance dates of up to two days, ranking by total excess and breaking ties by earliest onset. No site-year fell below the two remaining blocks required for this sensitivity. B shows two retrospectively selected Wyoming windows. Left and right points at each date are sites 56-033-0002 and 56-033-0007. Added dates enter only the three-day sample.

A one- or two-day calendar shift gave R of 1.064 or 1.104 in development and 1.224 or 0.973 in 2024. Deleting one state at a time yielded ranges 0.921–1.019 and 1.060–1.812. Deleting a common year-block across sites gave 0.940–1.167 and 1.122–2.144. These are deterministic influence diagnostics. They have no nominal confidence level.

## Exploratory analysis of shared schedules

We specified a [secondary diagnostic](dependence-plan.md) after examining the primary results. Let Xⱼ be the vector of random contributions from one year-block-weekday stratum across sites, with zeros for missing blocks. In the shared-date design the vector has 30 equally likely realizations. Write Cⱼ for its covariance and T for the network sum of squared changes. Expanding T = ‖Σ Xⱼ‖² gives

**Var T = Σⱼ Var(‖Xⱼ‖²) + 4 Σ(j &lt; k) tr(Cⱼ Cₖ).**

The second sum runs over unordered distinct pairs. Each cross term has zero covariance with every squared norm and every other cross term because at least one independent, centered vector appears once. Its second moment is the trace of the product by conditioning on one vector. For independent site calendars one instead sums scalar variances. Both designs have identical expectations. [Code](dependence.py) checks these identities by direct enumeration on two sites and two strata.

|Panel|T|Expected T|SD shared|SD independent|Departure in shared SD|
|---|---:|---:|---:|---:|---:|
|2021–23|4260.61|4286.65|846.54|291.46|−0.03|
|2024|1373.00|804.58|208.23|86.03|2.73|
|2024 excluding Sheridan County|833.66|756.50|189.15|71.72|0.41|

T and its SD have units (µg/m³)². Sharing calendar choices increased dispersion in both panels. The SD gap fell modestly from 122.20 to 117.42 after the county deletion. Under independent draws the full 2024 departure would be 6.61 design SD. The actual calendar was deterministic. These are neither tail probabilities nor measures of population uncertainty.

The two Sheridan County records had changes of −16.714 and −16.124 µg/m³. Together they supplied 491.26 of 568.42 units of net excess over the benchmark. Omitting the county yielded R = 1.102. July 14, October 6 and October 12 were weekend dates entering only the denser sample at both sites. The [source audit](county.txt) matched all 420 selected site-days to companion hourly summaries. Differences in means were below 0.1 µg/m³. All 22 site-days above 35 had 23 or 24 hourly observations and method code 170, although method 209 was also present on lower days. Ten high values had event-included flags. These summaries draw on the same underlying observations. They cannot establish source identity, instrument accuracy or whether smoke explains the alignment.

## Interpretation and limits

Exact weekday counts did not prevent substantial changes on the same records. The comparison failed to show a consistently larger periodic error across panels. A few locations can dominate pooled squared error even while sign changes are widespread. Shared-date randomization preserves spatial coincidence in the reference design, which materially changes its dispersion.

Monitors were selected for completeness, sites could recur, and the same calendar hit many sites. Partial-year windows omit late December and other incomplete periods. The schedules emulate timing alone and omit sampler-specific differences. The random alternative is a diagnostic with unequal intervals. Operational feasibility was not tested. Influence checks were descriptive and no multiple-testing claims are made. An extension could use independently documented monitor transitions and paired continuous records to distinguish timing from hardware changes. This analysis cannot attribute historical trends to either.

Data, code and review records are indexed in the [reproduction guide](README.md). See the [literature and archive log](sources.md) for search limits. AI-generated draft for human review. Potential venue for a methods note is the Journal of the Air & Waste Management Association.
