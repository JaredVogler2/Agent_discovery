# When a shared planting-to-emergence delay requires dependence on planting week

*Methods note on published US corn progress percentages*

## Abstract

State reports summarize planted and emerged area without matching fields. Can two seasons share a delay distribution? In weekly USDA corn reports from Iowa (2018–21) and a locked Illinois panel (2022–25), **all 12 within-state pairs** admitted a shared 1–42 day delay law reproducing both percentage series exactly, if assignment to planting week could vary. Requiring independence from planting week excluded five pairs even with ±2 percentage points of flexibility. All three Iowa conflicts involved 2019, which failed alone. Illinois 2023 conflicted with both 2024 and 2025 even though every Illinois season admitted a separate independent fit. Integer witnesses and short inequalities settle each of the 20 single and paired tests under the model. An additional multiplicative stress of ±5% removed every rejection by the necessary test. The result identifies an assumption behind a failed fit, without establishing field-level dependence or a biological cause.

## Why the assignment matters

Two state curves can be compatible with a shared distribution of elapsed days under one allocation and incompatible under another. A delay model that samples from the same law for each planting week makes a stronger claim than one preserving only whole-season frequencies. This distinction matters when comparing development across wet, warm or delayed planting seasons. Aggregate curves cannot independently measure the joint law.

[Crop progress modeling](https://arxiv.org/abs/2212.06896) and [early growth-stage detection](https://doi.org/10.1016/j.rse.2020.111752) approach the problem from prediction and observation. [Planting practices and emergence](https://doi.org/10.3390/agronomy12020437) motivate possible within-season heterogeneity. The statistical idea of bounding differences using unpaired margins is established in [distributional bounds](https://doi.org/10.1017/S0266466609990168). We ask for one law simultaneously consistent with two incomplete weekly series in each of two seasons, then separately test independence from planting week. This differs from [R1](../R1/manuscript.md), where observations were already paired by bridge and delimited an interval for each record.

## Reports and quality checks

The [protocol](protocol.md) fixed Iowa as development and Illinois as transfer. We froze the Iowa results before extracting Illinois. For April–June weekly [USDA NASS Crop Progress](https://esmis.nal.usda.gov/publication/crop-progress) releases we used the state's current percentage in Corn Planted and Corn Emerged, checked year and Sunday headers, and linked subsequent revisions by reference date. A dash explicitly representing zero counts as zero. Missing tables supply no constraints. Neither the first nor last reported value implies a completed season. We excluded historical averages and previous-year columns.

The 104 releases gave 73 Iowa and 80 Illinois stage observations. Every season had 8–12 readings per stage, above the six-week gate. No cumulative decrease or emergence above planting on a shared date appeared. All 137 linked next-report values agreed. A [post-result audit](validation-plan.md) matched all four numeric columns of all 153 extracted rows to [alternate PDF presentations](pdf.csv). These are two formats of the same survey.

The survey notes describe subjective non-probability reports. County acreage estimates weight summaries, respondents may project to Sunday, and published estimates can be revised. We model each state-season as 100 fixed area units planted once and subsequently emerging once. Area weights, timing of inputs, late plantings, failures and replanting may make this assumption inaccurate.

## Compatibility and certification

Number planting weeks by i. Write d for the elapsed integer days between planting and emergence, 1≤d≤42. Group delays into six bins q=0,…,5 for 7q+1,…,7q+7 days. Emergence must be in week i+q or i+q+1. Conversely any allocation between these weeks can use delay 7q+4 throughout bin q. Planting on Monday or Sunday realizes the earlier or later option. Thus matching bin masses is sufficient to construct **one exact common daily distribution**. It does not identify individual daily probabilities. The chosen representative delays are a mathematical construction. Even the independence model allows weekday within the planting week to depend on the lag.

Let x(s,i,q,h) be the nonnegative area in season s, planting week i and bin q, with h=0 or 1 the extra week. Summing over i,h gives bin mass m(q), the same in each season, totaling 100. Sums over i≤t and i+q+h≤t must lie in reported planting and emergence bands, respectively. Pooling all planting earlier than seven weeks before the first reading into that boundary and planting later than the final reading into the next week preserves feasibility. The early boundary is extended for longer support.

* **A** allows arbitrary dependence. We tested feasibility at ±0.5 percentage points and then checked exact integer solutions at zero error.
* **B** requires independence of delay from planting week. With planting percentage P(t), cumulative planting within bin q through t must equal m(q)P(t)/100. A necessary relaxation **B−** lets the within-bin planting percentages range separately over the reported bands. Infeasibility rules out B. A sufficient test **B+** fixes P to the reported curve with the interpolation and tail rules of the protocol. Its success proves feasibility. Both were evaluated at ±2 points.

B− and B+ are linear at a fixed tolerance. For B−, if the planting band is [l,u], the cumulative bin mass must be between l m(q)/100 and u m(q)/100. Summing across bins also satisfies the overall planting band. Values of B− between the last infeasible and first feasible tolerances were bracketed numerically by bisection. B− can underestimate the tolerance B actually needs.

For fixed bin fractions f(q) and fixed P define C(t)=Σ f(q)P(t−q). Every cumulative emergence value between C(t−1) and C(t) is attainable, jointly for all t. Each cohort first eligible in week t contributes through t+1 either way, so splitting its mass affects only reading t. This provides an exact integer check of independence witnesses, including at unreported weeks. [Independent calculations](review.md) instead eliminated offset splits and optimized cumulative planting in each bin, matching all primary classifications.

## Results

![Exact pair compatibility and single-season controls](figure.svg)

**Figure 1.** Compatibility of the week-independent model B. Each pair may have its own common delay law. A simultaneous fit across all four years was not required.

The registered prediction required at least one pair in each panel with A feasible at half a point and B− infeasible at two points. Both panels met it. Every A fit even works at zero error. The following numbers bracket the minimum B− tolerance for each rejected pair, rounded outward to hundredths.

|Panel|Season pair|B− threshold, percentage points|A season fails alone at 2 points?|
|---|---|---:|---|
|Iowa|2018 and 2019|2.78–2.80|2019|
|Iowa|2019 and 2020|2.11–2.12|2019|
|Iowa|2019 and 2021|2.11–2.12|2019|
|Illinois|2023 and 2024|2.45–2.46|Neither|
|Illinois|2023 and 2025|2.21–2.23|Neither|

All other pairs and all single seasons except Iowa 2019 fit B at two points. Thirteen of these fourteen positive cases admitted B+ witnesses. In the one initially unresolved pair, Illinois 2022 and 2023, B+ failed while B− passed. A [separate registered check](validation-plan.md) produced an exact B example with weights (1,34,13)/48 on delays 4, 11 and 18 days and integer planting percentages within two points of the reports. The [witnesses](integer.csv) and [integer verifier](verify.py) cover all 20 positive A cases and all 14 positive B cases.

### Iowa 2019 already conflicts internally

Let a and b be the emerged percentages by May 12 and June 16, 2019. Under B−, the planting estimates within two points imply binwise lower bounds on a of (34,19,2,0,0,0) and upper bounds on b of (100,95,82,78,72,50). Thus 17b−13a≤1368 in every bin and hence overall. Emergence estimates require a≤7 and b≥86, giving at least 1371. This small separation is enough for rejection at the chosen tolerance. Since 2019 alone suffices, the three Iowa pair failures provide no separate evidence at two points for a between-season conflict.

### Illinois has a cross-season obstruction

The [review](review.md) gives all coefficients and [code](bounds.py) for a hand-checkable certificate. Under B− every row below must have nonpositive average using the same six bin weights.

|Emergence constraint|q=0|1|2|3|4|5|
|---|---:|---:|---:|---:|---:|---:|
|a • Apr 30, 2023|10|2|−6|−6|−6|−6|
|b • May 19, 2024|−22|3|13|20|34|42|
|c • May 26, 2024|−19|−6|19|29|36|50|
|d • May 18, 2025|−24|−4|18|34|43|49|

For row a subtract the highest allowed emergence (6) from the least planting through q+1 weeks earlier. For the others subtract the highest possible planting through q weeks earlier from the lowest allowed emergence. Thus 5a+b+c has entries (9,7,2,19,40,62), and 8a+3d has (8,4,6,54,81,99). Both are strictly positive in every bin. Their averages cannot be nonpositive. These inequalities were found after testing. They verify both rejections independently of floating-point precision. The two pairs share one season, so they do not represent independent replications.

## Fragility and interpretation

Revisions had no effect. Extending support to 56 days left primary classifications unchanged. Restricting delays to 8–28 days made Illinois 2024 infeasible even for A at half a point, affecting its three pairs. Illinois 2023 and 2025 still gave the contrast. Most importantly, widening each report by an additional ±5% of its value **removed every B− rejection**. This is an uncertainty scenario. Relaxation success does not establish true B feasibility or measure denominator drift.

The statement that a shared law requires dependence is conditional on lag support, the common-area interpretation and the stated bands. Mixed geographic composition, changes in weighting, timing of reporting, weather, cultivar, replanting and genuine changes in delay could all contribute. No field-level distribution, causal mechanism, survey variance or population prevalence follows from these finite tests. The useful distinction is between rejecting a shared delay and rejecting the way it is assigned to planting cohorts. A decisive agronomic extension would link planted areas to emergence dates and acreage weights in the same fields.

[Reproduction](README.md) · [Data and prior work](sources.md) · [Independent review](review.md). AI-generated draft for specialist review. Potential venue is *Agricultural Systems*.
