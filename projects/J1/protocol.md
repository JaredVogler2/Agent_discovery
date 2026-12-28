# J1 · Can the reporting grid change a post-earthquake completeness proxy?

2026-12-28 UTC. Before registration inspected service documentation, a single HTTP HEAD status and prior literature only. No catalog values or simulations inspected. We study the uncorrected maximum-curvature proxy MAXC, defined here as the center of the most populated 0.1-magnitude bin, taking the smallest center on a frequency tie. This is not the detection threshold itself.

## Exact reporting ambiguity

For a magnitude x, assign integer bin j=floor(10x+1/2), with center j/10, including signed values. Suppose only the nearest hundredth r=floor(100x+1/2) survives. Its possible original bin is fixed except when r ends in 5 modulo 10. Those records can fall on either side of the corresponding tenth boundary. Allow independent within-cell values, never changes of observed event membership. Predict exact feasible modes as follows. To test a target j, assign every touching ambiguous record to j. Cap other bins at that target count, less one for smaller bins. Process boundaries in increasing order, filling the lower bin to capacity as far as possible before sending the remainder upward. Fail the target if any fixed or carried count exceeds capacity. Compare against the simpler rival that tries only routing all ties left or all right.

Enumerate five bins, all fixed and four boundary counts independently 0..2, excluding all-empty. Compare every attainable mode against exhaustive enumeration of splits at the four boundaries. Require exact support agreement and at least one mode missed by the two global choices. Check for a noncontiguous support and report the first example or absence. Preserve actual feasible sets, not just their ranges.

## Pure double rounding under fixed detection

Generate 2,000 synthetic catalogs, each 1,000 recorded events. Use Python random.Random(20261228), sequential draws in replicate order. Sample proposed magnitudes −log10(U) from a unit-b exponential law on [0,∞) (use U=1−random()). Detect with probability 1/(1+exp(−(x−1)/0.15)) via a second independent random() draw. Continue until 1,000 accepted per catalog. Keep identical detections in both pipelines. Compare direct binning with rounding first to hundredths then binning. Predict at least 5% of catalogs shift by at least 0.1 in MAXC. Require exact support to contain direct MAXC in every case. Report shift frequencies by sign and size, mean signed shift, and 95% Wilson interval for any shift as Monte Carlo uncertainty only. This isolates rounding under a stationary model. No physical detection changes are simulated.

## Public paired histograms

Choose six California-region sequences for geography and recency before inspecting observations. UTC anchors below are rounded analysis starts shortly after the triggering earthquake. They are not claimed exact hypocenters or origin times. Use USGS ComCat FDSN event service, type earthquake, within 100 km, all depths and magnitude types, no magnitude cutoff, sorted by increasing time. Early and late windows are [start,start+7 days) and [start+7 days,start+14 days). If a query hits service limits split by time. Reject duplicate IDs within each sequence, missing or nonfinite magnitude. Record magnitude-type counts. No declustering or attribution of individual events to the mainshock.

|Label|UTC start|Latitude|Longitude|
|---|---|---:|---:|
|El Mayor|2010-04-04 22:42|32.28|−115.30|
|Napa|2014-08-24 10:22|38.22|−122.31|
|Ridgecrest|2019-07-06 03:21|35.77|−117.60|
|Antelope|2021-07-08 22:51|38.51|−119.50|
|Ferndale|2022-12-20 10:36|40.53|−124.42|
|Mendocino|2024-12-05 18:46|40.37|−125.02|

Use only pairs with ≥30 records in each window. Require at least three eligible pairs or call the field comparison inconclusive. Tabulate all exclusions. Compute baseline MAXC by directly binning available decimal reports. Then impose hundredth storage on the reports, compute sharp modal sets and exact possible early-minus-late differences via independent completions. Require every baseline difference included. Predict at least one eligible pair admitting strictly opposite signed differences under this reporting model. Separately predict at least one strict reversal under common all-left versus all-right policies applied to both weeks. Report each failure. Repeat with ML only (case-insensitive) at the same eligibility rules. Additionally report possible signs using only actual decimal reports rounded to nearest tenth with half-up, half-down and half-even ties under matched policies. No sensitivity result rescues a failed prediction.

The catalog values already incorporate varying precision, magnitude scales, censoring and network history. A within-cell envelope is a mathematical sensitivity diagnostic. It is not a reconstruction of USGS rounding or proof that reporting caused real incompleteness. Keep the signed effect sizes and ties, coverage, source checksums, formulas, code and all outcomes. No p-values or inference about the frequency of ranking errors across seismic populations.
