# L3 · When a persistent spatial mean lacks a persistent local exceedance

2026-12-28 UTC. Inspected CoastWatch ERDDAP metadata, a connectivity sample for 1–10 January 1982 at 40.125°N 69.875°W outside the study sites, and prior literature and code. No study SST values inspected.

## Question and mechanism

Can a five-day run of extreme mean sea surface temperature occur without even one overlapping five-day run at a contributing cell? A percentile computed after averaging need not equal the mean of cell percentiles. To separate this mechanism, also demand the spatial mean exceed the **mean of cell thresholds on every event day**. Then at least one locally hot cell must be present each day. A coherent monotone front in threshold-relative temperature (all cells nondecreasing or all nonincreasing) cannot do this without sustaining a local exceedance. A finite translating warm ribbon could.

Test a rectangular pulse over n ordered cell centers. Cell i has positive excess on days ih through ih+w−1 only (i=0,…,n−1), otherwise its excess is negative. Same two levels everywhere, chosen so that k simultaneous cells suffice for positive spatial mean and k−1 do not. The static common pulse control sets h=0. Predict that the longest positive-mean run is w at h=0. For h≥1 and w<(k−1)h+1 it is zero. Otherwise predict w−(k−1)h when w<kh and w+(n−2k+1)h when w≥kh. Check direct simulation for n=1…12, k=1…n, w=1…12 and h=0…8 days. Report longest length for n=6 and w≤4, and whether any k≥2 gives length ≥5. Refute formula upon any mismatch. This is an idealized center-sampling model of threshold-relative excess, with no attribution to ocean currents.

## Frozen observational test

Source [NOAA daily OISST v2.1](https://coastwatch.pfeg.noaa.gov/erddap/griddap/ncdcOisst21Agg_LonPM180.html). Four west-to-east transects in contrasting boundary current regions. Each includes six consecutive cells spaced 0.25° starting at the listed western center. Each has a common latitude for equal area.

|Region|Latitude|First longitude|
|---|---:|---:|
|NW Atlantic|39.125|−71.875|
|California|36.125|−124.875|
|Japan|34.125|141.125|
|East Australia|−33.875|152.625|

Retrieve January 1982 through December 2022, require complete daily values. Archive raw SST in integer hundredths of °C after checking precision and coordinates. Missing transects or dates make the full panel inconclusive. Keep any complete transects descriptively without substitution. ERDDAP timeouts may require splitting requests or another mirror of the same product. The cells are smoothed analyses, not independent thermometers.

Use 1982–2011 for thresholds and all 2012–2022 for evaluation. For each of the six cells and separately their daily sum, compute the linear interpolated 90th percentile of 330 baseline observations per calendar month-day (30 years × 11-day centered moving window). Use a cyclic 365-day baseline calendar after removal of February 29, then cyclic 31-day centered arithmetic smoothing of thresholds. For leap days use the average of adjacent smoothed thresholds. Retain every test date. Use exact or scaled-integer comparisons and strict greater-than. This is a transparent variant of the [Hobday et al.](https://doi.org/10.1016/j.pocean.2015.12.014) convention. No gap joining. The six-cell sum and summed cell thresholds are equivalent to means for comparisons.

Find maximal consecutive runs of at least five days exceeding the percentile of the sum. A run is isolated if it does not overlap even one day of any ≥5-day local exceedance run. Classify it as supported if the sum also exceeds the sum of cell thresholds on every day of that entire run. Discard aggregate runs starting or ending within the first or last four evaluation days to avoid incomplete local overlap classification. Never split at year boundaries. Record all aggregate events, start, end, number of overlapping local series, daily hot cell masks and minimum margins. Report controls for mean cell threshold as the primary detector (all its own ≥5-day runs), three-cell halves with separately estimated aggregate percentiles, and zero joining throughout.

- Primary prediction is ≥1 isolated aggregate event among the four complete transects. Separately predict ≥1 isolated and supported event. Report the longest, counts by transect and all contrary cases. Neither prediction requires an assumed translation.
- More restrictive secondary tests for isolated supported events ask whether each active cell is hot on a single contiguous subrun within the event, and whether the first hot days of ≥3 active cells are monotone along the transect with at least three distinct start dates (either direction). Require both for an ordered handoff. Predict ≥1. Also report exact match of the within-event masks to some six-cell pulse above, allowing a temporal offset, reversed direction, w=1…4 and h=1…8, touching at least three cells. No prediction of such a match. Compare with a static sequence of masks having no temporal change, which cannot be supported and isolated.
- Sensitivity requires an extra 0.10 °C above every threshold, recomputing all local runs and mean tests. Separately require the isolated supported finding to survive a conservative direction of uncertainty, raising the two aggregate criteria 0.10 °C and lowering each cell threshold by 0.10 °C for the overlap test, keeping original event boundaries for that check. These are stress tests, not instrument uncertainty estimates. Report any failures.
- Check extreme classifications against stored integer data. No fitting, stochastic seeds, population inference or optimization over locations. The test establishes logical compatibility with staggered extremes. Threshold estimation, changing regional background, smoothing, unresolved shorter local warming, noise and subgrid effects can produce patterns without a moving feature. Recheck prior work after observing results.
