# Can a moving warm feature sustain an extreme spatial mean while every local exceedance is short?

Methods note for review · 28 December 2026 · No authorship assigned

## Abstract

A six-cell mean can remain above threshold for ten days even when a translating pulse heats each cell for just four. In daily NOAA sea surface temperature analyses from four fixed transects, however, only one of 221 qualifying mean events failed to overlap a five-day local event. That single case depended on the distinction between the percentile of the mean and the mean of cell percentiles. No primary example survived both tests. Two Australian three-cell controls did. We tested whether a common moving interval could reproduce their daily hot-cell patterns, allowing fractional-day delays and unobserved onset or termination. Both patterns fit within the five observed days, only one fit with a day added at either end, and neither fit with four. These controls illustrate how choices about threshold and observation window affect a motion interpretation.

## Background

An extreme temperature episode identified from a spatial average does not tell the reader which local habitats stayed hot. Did any contributing series pass the same duration requirement? If hot cells changed from day to day, could one steadily translating feature have produced those changes?

The five-day convention follows [Hobday et al. (2016)](https://doi.org/10.1016/j.pocean.2015.12.014). [Pilo et al. (2019)](https://doi.org/10.1029/2019GL084928) studied sensitivity to ocean model resolution. [Ren et al. (2025)](https://doi.org/10.1029/2024GL113211) described movement and duration of clustered events. [Northwest Atlantic observations](https://doi.org/10.1038/s41598-021-97012-0) point to both ocean advection and atmospheric influences. We hold the gridded product fixed and test overlap and compatibility with a translating feature. The data alone cannot establish a physical cause.

## Methods

### Separating persistence from aggregation

At each date let A be the sum of equal-area cells, Q the seasonal 90th percentile threshold for that sum, and P the sum of individual seasonal thresholds. The identity A−Q = (A−P) + (P−Q) shows why an exceedance can occur without any hot cell when P>Q. The primary detector takes maximal runs of at least five consecutive days with A>Q. Call a run *isolated* if no individual run of at least five days overlaps it, even by one day. Classify an isolated run as *supported* if A>P throughout. This last condition requires at least one hot cell every day. The supplying cells must change because a cell hot throughout would preclude isolation. Support is stronger than simply finding at least one hot cell.

### Translating features

On a row where all threshold-relative temperatures increase monotonically, any cell positive on the first day stays positive. For decreasing temperatures the last day suffices. Hence a monotone crossing alone cannot produce an isolated supported run. A finite warm ribbon can do so.

Give cell i a pulse starting on day ih and lasting w days, for i from zero through n−1. Choose the hot and cool levels so that k simultaneous hot cells are necessary and sufficient for a positive mean deviation. Any k consecutive cells overlap for D=max(0,w−(k−1)h) days. The n−k+1 start dates for such overlaps are h days apart. The longest run has length D if D<h and D+(n−k)h otherwise. This holds for nonnegative integer h, including the synchronized h=0 control. The [full proof](proof.md) and [deterministic enumeration](pulse.csv) distinguish these model calculations from temperature observations.

For fractional delays fit an interval [a+ih,b+ih) to the daily hot bits. Duration b−a lies in [1,4] days and signed delay h in [−8,8] days per cell. Each observed hot time t requires a≤t−ih and b>t−ih. Neighboring cool times provide opposite bounds. A never-active cell must finish by the first day or start after the last. For each resulting alternative write L<a≤U and M<b≤V for the bounds on the two intercepts. Then L<U, M<V, L+1<V and M<U+4 are necessary and sufficient. They project to intervals of possible h. This use of linear inequalities is related to [digital straight line recognition](https://www.dgtal.org/doc/stable/moduleArithDSSReco.html). The observation window clips the two edges and we test both hot and cool samples.

An additional deduction after enumeration simplifies the computation. The active indices form a contiguous block because any translated interval of length ≥1 intersecting the integer sampling window covers an integer observation. Once direction is specified, absent cells on the approach side must already have finished, and those on the other side have yet to begin. Thus only two branches are needed. For an event lasting at least five days, any first-day hot cell i and last-day hot cell j imply (j−i)h>0. If a fit exists the sign is forced, though the delay magnitude need not be identified.

### Transects and controls

We specified four six-cell transects before inspecting their series. At each latitude take six centers from the western longitude eastward in 0.25° increments.

|Region|Latitude|Western center|
|---|---:|---:|
|Northwest Atlantic|39.125° N|71.875° W|
|California|36.125° N|124.875° W|
|Japan|34.125° N|141.125° E|
|East Australia|33.875° S|152.625° E|

The source is [NOAA OISST v2.1](https://doi.org/10.25921/RE9P-PT57), a daily gridded analysis ([Huang et al.](https://doi.org/10.1175/JCLI-D-20-0166.1)). Dates missing from a CoastWatch distribution required [two additional NOAA archives](psl-audit.md). All 8,280 available overlap values for East Australia agreed across the historical distributions. We used 1982–2011 to set thresholds and 2012–2022 for evaluation. For each calendar date we pooled 30 centered 11-day windows on the cyclic 365-day calendar excluding February 29, linearly interpolated the 90th percentile and applied 31-day centered cyclic smoothing. February 29 uses the mean of adjacent smoothed values. Comparisons use exact integer scaling. This variant differs from [Oliver's reference implementation](https://github.com/ecjoliver/marineHeatWaves/blob/d7292bf08ade0af213fa760b0d7e4adfe5f52894/marineHeatWaves.py) in calendar handling and uses no gap joining. Runs can span years. We excluded runs touching the first or final four evaluation days to protect local overlap checks.

Controls use A>P as the detector itself, shorter three-cell western and eastern panels, and a common 0.10 °C threshold increase. An opposing stress test holds original dates fixed, requires both aggregate criteria to clear 0.10 °C per cell and lowers individual thresholds by 0.10 °C. These margins are diagnostic. They have no probability interpretation.

## Model results

The longest-duration formula agreed with simulation on 8,424 profiles. For n=6, w≤4 and k from one through six, the longest possible runs were 24, 10, 5, 4, 4 and 4 days respectively. The ten-day example uses h=2, w=4 and k=2. Synchronized pulses of the same width exceed for four days. The result concerns threshold-relative temperatures, with pulse amplitudes chosen explicitly in the [model](proof.md).

![Synthetic pulse example and two ordered masks](pulse.svg)

**Figure 1.** Simulated occupancies. The upper panel counts a mean exceedance when at least two cells are hot. The lower left panel admits delays strictly between two and three days per cell. On the lower right, the first cell requires a duration above two days while the middle cell requires one below two. Daily ordering is insufficient to infer translation.

The fractional solver agreed with exhaustive delay tests on all 4,096 possible three-cell four-day masks, including endpoint inclusion. Among 810 three-cell five-day patterns with daily coverage, a single subrun per active cell and no persistent cell, 126 fit the real model and 54 fit the integer model. Of 150 patterns with three distinct ordered onsets, 20 fit on whole days, 40 required fractional parameters and 90 were impossible. These are counts of masks, with no weighting by ocean prevalence. [Independent verification](synthetic-review.md) confirmed the enumeration. The pulse model tests bit patterns only and places no restrictions on the actual temperatures beyond each threshold decision.

## Observed events

All 359,400 temperatures were available. Of 222 six-cell mean runs, one Northwest Atlantic run touched the evaluation boundary. The other 221 comprised 75 in the Northwest Atlantic, 59 in East Australia, 37 in California and 50 in Japan.

|Detector and panel|Extra cutoff per cell|Included runs|Isolated|Isolated and supported|
|---|---:|---:|---:|---:|
|Percentile of six-cell mean|0|221|1|0|
|Mean of six cell percentiles|0|200|0|0|
|Percentile of six-cell mean|+0.10 °C|200|0|0|
|Mean of six cell percentiles|+0.10 °C|185|0|0|
|Percentile of western three-cell mean|0|245|0|0|
|Percentile of eastern three-cell mean|0|194|2|2|
|Mean of eastern three cell percentiles|0|193|2|2|
|Percentile of eastern three-cell mean|+0.10 °C|178|1|0|

The only primary isolated event lasted six days, 26–31 October 2018 off Japan. There was at least one locally hot cell each day. On 30 October the spatial mean cleared its own threshold by just 0.00084 °C and fell 0.03806 °C short of the mean of local thresholds. Those are numerical margins in the detector, far smaller than precision appropriate for physical interpretation. The isolation prediction passed, but the support and ordered-handoff predictions failed. No primary event qualified for pulse fitting.

Among the half-transect controls the two supported events occurred on the same three eastern cells off Australia. Both passed the ordered handoff test, requiring at least three distinct monotone onset days and a single hot run per active cell inside the event. Their minimum margins above mean local thresholds were 0.00803 and 0.01599 °C. Both appeared under the alternative detector, which shares the same observations. Neither persisted as a supported isolated run after the common cutoff increase. No case passed the opposing stress test. See [all 48 combinations](counts.csv) and [independent checks](field-review.md).

## Exploratory check of event boundaries

These cases were selected after seeing the controls. Looking up their masks in the enumerated table gave a westward fit for both. We then [recorded the guard-day test](guards.md) before inspecting their neighboring masks. Each extra date adds three requirements to the same pulse. A cool day is informative because the fitted pulse must miss those sampling times.

![Daily local events on three Australian cells, with four days on either side](guards.svg)

**Figure 2.** Observed daily threshold classifications in the eastern half of the Australian transect. A colored cell in the hot class lies strictly above its own threshold. The box marks the original five observations in time. Widening the window admits observations that can contradict the single-pulse model.

|Original dates|Delay within five days, days per cell|With one extra day per side|With four per side|
|---|---|---|---|
|28 July–1 August 2015|(−2, −1)|No fit|No fit|
|28 February–3 March 2016|(−1.5, −0.5)|(−1.5, −0.5)|No fit|

All displayed endpoints are excluded. In 2015 the central mask fits only at fractional delays. The adjacent days are entirely cool. With those included, the first cool days after the hot runs are days 3, 5 and 5 from east to west, counting onset as day 0. The two-day step requires a delay magnitude above one, while the zero-day step requires one below one. No constant delay meets both requirements. In 2016 a delay of −1 day per cell and duration four days still work with one day of context. More distant preceding hot runs in both examples rule out a single pulse covering all thirteen days. This does not rule out a moving feature embedded in a more complicated history.

Seven common shifts to the local thresholds, from −0.10 to +0.10 °C, were tested on the same windows. Both central fits disappear at +0.01 °C even though some cell is hot every day. The 2015 pattern fits again at +0.05 °C, including the one-day guards, after different hot bits drop out. Neither central event has daily occupancy at +0.10 °C. No shift admits either thirteen-day pattern. All [42 interval results](guards.csv) agreed with an independent sample-time enumeration. This comparison retains original dates and tests compatibility alone. It does not reclassify the original mean events.

## Interpretation and limits

The strongest result is a negative one for the proposed application. Spatial averaging can produce long runs from staggered short pulses, but the registered six-cell panel offers no supported example. The control cases show how a convincing within-event pattern can fail a check against neighboring days. The [long regional Tasman Sea event of 2015–16](https://doi.org/10.1038/ncomms16101) is a different spatial and temporal estimand. We do not interpret our two local sequences as new evidence for that event's cause.

A daily analysis smooths observations and estimates conditions in data gaps. Local temperatures are correlated, and a pulse could be narrower than the grid or vary in shape, direction or intensity. Background heating, moving seasonal thresholds and errors in estimated percentiles can create or suppress apparent movement. Exact delay intervals apply to the specified binary model. They provide no statistical uncertainty interval for current speed. Four selected locations, repeated analyses and two post hoc examples cannot establish general rates. The next discriminating test would freeze both event boundaries and independent current measurements on new transects.

All code, protocols, references and reproduction commands are in the [study archive](README.md). A potential venue after broader evaluation is *Journal of Atmospheric and Oceanic Technology* as a methods note. This draft makes no invention claim.
