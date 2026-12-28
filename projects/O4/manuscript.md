# One extra ring-width series can reverse the effect of a pointer-year threshold on growth synchrony

Methods note for human review • 2026-12-28 UTC

## Abstract

A negative pointer year marks unusually poor growth across a specified fraction of ring-width series. Under an inclusive 75% rule, collections with 11, 12 and 13 series need 9, 9 and 10 declines. How much does this integer step change the coincidence of poor growth across collections after accounting for individual event rates? We used 5,427 complete series from 199 western US collections over 1900–1949. We held growth histories fixed and varied replication through nested random cohorts. In Arizona and New Mexico the expected temporal covariance of negative pointer flags at depth 12 exceeded the average at depths 11 and 13 by 13.7% and 15.1%, falling short of our 25% prediction. A separate, prospectively specified test in Colorado and Utah predicted an excess of at least 8% and a deficit of at least 8% under strict majority above 75%. Both held. Averaging across all 11-series subsets of 12 removed the expected shift and left 20.8% and 16.0% of the original root mean squared change in those two panels. This adjustment targets comparability at a specified sample depth. It did not consistently improve agreement with the full collections.

## Background

Climate and forest responses can influence [spatial coherence of tree growth](https://doi.org/10.1073/pnas.1514717113). Pointer-year analyses instead flag unusually widespread changes. For example, the [pointRes](https://doi.org/10.1016/j.dendro.2015.05.006) relative-growth method asks how many series depart from their own earlier mean. Earlier studies considered [sensitivity to tree and stand thresholds](https://tree-ring.org/wp-content/uploads/2017/08/trace-vol-6.pdf), [detection algorithms](https://doi.org/10.1016/j.dendro.2018.11.004) and [spatial patterns](https://doi.org/10.1016/j.dendro.2006.05.004). Here we ask whether the same percentage rule applied to adjacent sample sizes changes network covariance on identical years. The comparison identifies a property of the measurement procedure. The data alone cannot attribute growth declines to drought or identify historical changes in replication as the cause of a reported trend.

## Data and design

We took the first 60 three-digit NOAA template codes per state in alphabetical order from the US [International Tree-Ring Data Bank](https://www.ncei.noaa.gov/products/paleoclimatology/tree-ring). We retained total-width series complete in 1896–1949, including zeros. Missing, negative or nonnumeric entries, all-zero four-year reference windows, ambiguous IDs and repeated numerical vectors within a collection were screened out, retaining the first ID for identical vectors. We required 13 series per collection. The [dataset citation tables](sources.md) give investigators, landing pages, DOIs and original publications when supplied. We refer to series because distinct cores can come from the same tree. A collection need not correspond to an independent forest.

For year t from 1900 to 1949, a decline means width at most 60% of mean width over the four previous years, matching the mathematical negative-event threshold in [pointer.rgc](https://github.com/cran/pointRes/blob/master/R/pointer.rgc.R). Widths in integer micrometres permit exact comparisons, including equality. In each collection we independently draw a uniform random ordering of complete series. The first m remain fixed for all 50 years. This nested intervention changes membership and depth without time variation in the selected cohort.

Let pᵢₜ(m) denote the chance of a negative pointer year at collection i and year t. For K declines among N eligible series, the probability is

    p = Σ(k=q..m) choose(K,k) choose(N−K,m−k) / choose(N,m).

The inclusive quorum is q = ceil(3m/4). The strict version is floor(3m/4)+1. C(m) averages over distinct unordered collection pairs the temporal mean of pᵢₜpⱼₜ minus the product of the temporal means. This is exactly the expected covariance of binary flags with divisor 50. Independence of draws across collections justifies multiplying the probabilities, including for products involving different years. We need no independence across years or assumption of random forests. L = 2C(12)/(C(11)+C(13)) expresses the middle value relative to the endpoint average. Covariance removes the coincidence expected under independent calendar alignment with these marginal rates. It remains sensitive to event prevalence.

### Why the centered comparison is informative

For the inclusive rule, any flag at 11 persists at 12 because the same nine declines suffice. Any flag at 13 requires at least nine declines already present at 12. Thus raw coincidence at 12 cannot fall below either neighbor. Under the strict rule, the 12-series quorum becomes ten and these inequalities reverse. Centering removes both guarantees. For example, suppose two collections have 13 series each and identical numbers of declines, 13 in one year and nine in the next. Under independent draws their expected two-year covariance is (1−p)²/4, where p is the probability of qualifying in the second year. At depths 11, 12 and 13 the inclusive p equals 6/78, 4/13 and zero. Centered covariance has a trough despite the peak in raw coincidence.

The [initial plan](protocol.md) required C(12) above both positive endpoints and L≥1.25 in Arizona and then withheld New Mexico. After that test, the [transfer plan](transfer-plan.md) required L≥1.08 inclusive and L≤0.92 strict, with corresponding extrema in both previously unopened state panels. These are two different tests. All other depth and omission checks are descriptive. We also drew 5,000 nested cohorts per state and compared simulated means with analytic expectations.

## Results

|State|Collections|Series|C(11)|C(12) inclusive|C(13)|L inclusive|L strict|
|---|---:|---:|---:|---:|---:|---:|---:|
|Arizona|51|1,364|0.015096|0.018440|0.017339|1.137|0.867|
|New Mexico|47|1,305|0.025794|0.032406|0.030491|1.151|0.845|
|Colorado|50|1,163|0.002589|0.003235|0.003001|1.157|0.858|
|Utah|51|1,595|0.003646|0.005154|0.004692|1.236|0.768|

The initial magnitude prediction failed in both states. The separate transfer predictions held. Only depth 12 among these three permits an exact 75% tie. Treating it as a failure reduced C(12) to 0.002397 in Colorado and 0.003200 in Utah, below both neighbors. Absolute covariances were much smaller in these states. The largest proportional peak occurred in Utah, where the arithmetic excess over the endpoint average was about 0.000985.

![Covariance peaks and troughs by sample size and residual changes under subset averaging](figure.svg)

**Figure 1.** A compares rules normalized within each state. The horizontal reference is the average at the two neighboring depths. B shows the deterministic root mean squared change from a nested sample of 11 when the original membership is unknown. Shorthand “binary” denotes the inclusive 12-series flag.

Empirical 2.5th to 97.5th percentiles for the inclusive middle covariance minus the average of its neighbors were 0.00104–0.00360, 0.00245–0.00634, 0.000118–0.000877 and 0.000411–0.001677, respectively, in table order. Every simulated difference was positive. These are design distributions for the fixed records. The [independent checker](review.md) used exact recursive sampling probabilities. Analytic results for all four states agreed with the permutation means to within three Monte Carlo standard errors.

|State|L omitting one collection|L omitting one decade|L after prefix thinning (collections)|L at depths 15–17 (collections)|
|---|---:|---:|---:|---:|
|Arizona|1.127–1.143|1.131–1.188|1.083 (28)|1.115 (46)|
|New Mexico|1.142–1.157|1.143–1.171|1.119 (30)|1.105 (42)|
|Colorado|1.137–1.170|1.131–1.305|1.115 (20)|1.124 (44)|
|Utah|1.225–1.250|1.213–1.253|1.227 (34)|1.178 (42)|

All entries here use the inclusive rule. Thinning kept one series per prefix obtained by removing the final ID character, then reapplied the 13-series minimum. Prefix grouping can conflate unrelated trees and leave related series together. The deeper comparison centers on 16 and requires ≥17 series. In contrast, replacing binary flags by sample proportions of declines or mean individual relative widths gives constant expected covariance at all depths by linearity and independent collection draws. Proportion-based covariances were 0.02767, 0.04320, 0.00735 and 0.01032 respectively. These controls isolate the threshold operation.

## A fixed-depth adjustment

Let A denote the observed network covariance using 11 series, B the inclusive version after adding a twelfth, and S the covariance obtained by assigning each collection-year its mean 11-series flag over all subsets of its twelve. For K declines among the twelve this score is zero below nine, 1/4 at nine and one above nine. At a tie only omissions of one of the three nondecliners preserve the flag. This is a finite [all-subsets statistic](https://doi.org/10.1214/aoms/1177730196). To obtain the expected 11-series flag for every possible 12-series population, the score at each count is forced by considering that population itself. A binary score cannot achieve it at nine.

If the same original 11 series are identifiable, simply retaining them removes this particular change by construction. When the original membership is unknown, the omitted index conditional on the unordered 12-series set is uniform and independent across collections. Temporal covariance is bilinear across two collection vectors. It follows that S equals the conditional expectation of A given the unordered sets. Therefore

    E[(B−A)²] = E[(S−A)²] + E[(B−S)²].

This ensures some protection, with no universal guarantee that more than half the RMS change disappears. Our transfer test predicted a nonzero RMS ratio below 0.50 in each panel. The [deterministic calculation](population.md) classified observations by joint event status for pairs of years, then combined multivariate hypergeometric moments across independent collections. Its small example enumerated 1,728 assignments. Results agreed with simulation within 1.6 Monte Carlo standard errors.

|State|RMS(B−A)|RMS(S−A)|Population ratio|Simulation ratio ± MC SE|
|---|---:|---:|---:|---:|
|Colorado|0.000700|0.000146|0.2083|0.2124 ± 0.0027|
|Utah|0.001578|0.000253|0.1601|0.1579 ± 0.0019|

Both met the criterion. Simulated S exceeded A in 55.1% and 52.1% of draws, respectively. The target matters. Against the binary covariance using all available series, simulated RMS errors for A, B and S were 0.000284, 0.000606 and 0.000245 in Colorado, but 0.000951, 0.000826 and 0.000925 in Utah. The adjustment improved on B only in Colorado.

## Interpretation

Reporting the inequality and the distribution of series counts can expose a replication artefact that survives subtraction of chance overlap. For comparability one can preselect a reference depth, retain common membership if known, or use the hypergeometric subset probability wherever replication permits. Uniform subset averaging is justified for the experimental design here. Preferential loss of sensitive trees, systematic age differences or investigator selection can violate that design in a historical chronology. The complete-series screen, shared dates and alphabetical archive sample constrain external validity. The synchronized depth switch across collections is a stress test. We did not estimate how often simultaneous switches occur, use an independent drought indicator, or test continuous chronology correlations from published studies.

The [reproduction guide](README.md) links evidence, contributor citations and independent reviews. AI-generated draft for human review. Potential venue is *Dendrochronologia*.
