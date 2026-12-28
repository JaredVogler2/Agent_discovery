# How missing reciprocal reports change the identification of simulated electricity timing errors

Draft research note for technical review, 2026-12-28 UTC. Potential venue *Electric Power Systems Research*. Authorship undetermined.

## Abstract

Two balancing authorities can report opposite signs of the same hourly interchange. If one authority moves all its timestamps by an hour, a single reciprocal pair does not identify which endpoint moved. We evaluated signed displacement detection across 20 authorities selected on prior reciprocal agreement. On six weeks of 2024 EIA-930 observations, a minimum-disagreement score recovered 232 of 240 simulated displacements even after any one additional pair label change. A fractional vote recovered 224. A separate 2025 validation yielded 228 versus 192. However, a simple majority rule that ranked candidates by count recovered 230 and 227 respectively and exceeded minimum-disagreement scoring after 100 MW rounding. The minimum-disagreement rule also abstained on two of six unchanged weeks in each year. Erasures and the treatment of small denominators materially affect the apparent advantage. These historical simulations do not establish actual reporting errors.

## Motivation

Physical data reconciliation already addresses discrepancies between opposite sides of reported electricity interchanges [1]. Related code for EIA demand and forecast series checks temporal offsets [2]. Recovery of node variables from pairwise differences has an extensive theory, including noisy channels and robust synchronization [3,4]. We ask a narrower empirical question. How well can a sparse, signed timestamp displacement be identified after measuring reciprocal timing on archived reports, and does a benefit survive an extra label error, a later year and a stronger vote comparator? We study reporting conventions and availability. Neither the telemetry nor the electrical network is directly observed.

## Data and design

We extracted U.S. Energy Information Administration 2024 and 2025 [EIA-930 interchange reports](sources.md) on 2026-12-28. Positive flow leaves the reporter's area [5]. We compared one report with the negative reciprocal, using UTC hour ending and MW as published. Windows span 168 hours from Monday 00 UTC plus two hours at either end. Missing, nonnumeric, nonfinite or duplicate cells on either side erase the pair for that week. Comparisons with fewer than eight distinct values on any series used for scoring or a top-two correlation difference ≤10⁻¹² erase the affected label.

The [original plan](protocol.md) at b09d822 fixed training weeks beginning February 5 and May 6, 2024. Pairs had to have Spearman correlation ≥0.80 at lag zero and a unique peak there among lags −1, 0, 1 in both weeks. Of 153 observed unordered pairs, 116 passed. Iteratively deleting vertices below degree three and retaining the largest remaining connected component left 51 edges on 20 authorities. Each test retained every selected node, even when all its labels were erased.

Tests began the first Monday of July through December 2024 except July 8. After the first results, a [second plan](holdout/plan.md) at 66d571c froze the same graph for the first Mondays of those months in 2025. For each week we scored the unchanged reports and every single authority displaced by either sign of one hour. Each of 40 simulated cases shares source data with the others. We report the full deterministic sample and omission ranges, without independent-trial confidence intervals.

For ordered codes a < b, denote the timestamps added to reports by sₐ and sᵦ. At lag h compare a's original report at t−sₐ with minus b's at t−h−sᵦ. The lag maximizing midrank correlation estimates sₐ−sᵦ. Strictly increasing transforms of each series preserve ties, order and thus all labels. The 2024 implementation checked this using 100x+|x|+17. Arbitrary losses varying through time need not preserve order. We separately rounded to 100 MW, ties away from zero, without changing training.

## Scoring and robustness

The joint rule selects the unique hypothesis with fewest disagreements on present labels among the unchanged case and every signed single displacement. Its improvement over unchanged for a given displacement is simply the number of matching incident labels minus the number of incident zeros. This follows by canceling nonincident edges and noting that opposite signed nonzero labels disagree under both hypotheses. Thus an equivalent implementation scores each node locally.

The registered comparator ranks candidates by the fraction of present incident labels supporting them, requiring a strict majority and a positive denominator. No contender yields unchanged. Ties for best among contenders and all ties for the joint rule count as failures. After 2024 results we also retained the same majority gate but ranked contenders by number of supporting labels. This exploratory count vote received a [separate 2025 check](holdout/count-plan.md) after the original two scores were known.

Robust recovery requires correctness for the observed labels and every substitution of one present label, keeping erasures fixed. We evaluated substitutions directly for all rules and derived a check for the joint score. For any fixed retained graph the minimum distance between distinct hypotheses equals the minimum of all degrees and all adjacent degree sums minus two. Null versus a displacement, or opposite signs on the same node, costs its degree. Nonadjacent nodes differ on both incident sets. Adjacent nodes can agree on their shared edge for opposite displacements and otherwise differ there, proving the formula. The training graph therefore has minimum distance three. An isolated vertex makes its displacements indistinguishable from unchanged.

Let g be the best rival loss minus true loss on the actual observations. For g ≤ 0 strict recovery has already failed. Otherwise the fewest substitutions to defeat it is ⌈g/2⌉. One change reduces a rival gap by at most two. For the closest rival there must be at least g labels agreeing only with truth in that comparison, and changing each to its rival label realizes a two-unit reduction. This prediction matched all empirical one-change tests. Direct shortest distances to failure agreed on 37,332 graph, label and truth combinations across all 74 simple labeled graphs on two through four vertices.

## Results

Each cell is the number correct initially and under every single substitution, respectively. Each displacement row contains 240 trials and each unchanged row six. The [independent check](review.md) and [temporal validation](holdout/README.md) reproduce the registered comparisons.

|Conditions|Minimum disagreements|Fraction vote|Count vote, exploratory|
|---|---:|---:|---:|
|2024 displacements|236 / 232|236 / 224|236 / 230|
|2025 displacements|236 / 228|234 / 192|236 / 227|
|2024 unchanged|4 / 4|6 / 6|6 / 6|
|2025 unchanged|4 / 4|6 / 5|6 / 5|
|2024 rounded displacements|206 / 71|174 / 0|206 / 77|
|2025 rounded displacements|210 / 86|178 / 0|210 / 91|
|2024 and 2025 rounded unchanged, each year|0 / 0|6 / 0|6 / 0|

![Weekly robust recovery counts in the original test and after rounding](weekly.svg)

**Figure 1.** Robust signed displacement recovery by week in 2024. November alone supplied the eight additional successes against fractional voting. Counting votes largely removed the difference.

The original prediction of ≥80% robust recovery and a strict advantage over fractional voting held. Omitting each week in turn left 192–198 joint and 184–198 fractional successes among 200. Paired gains ranged from zero to eight. The secondary ≥90% clean prediction held. Complete recovery of unchanged reports failed. July and November each lost an authority's entire incident set, creating ties with unchanged. On displaced trials 1,148 of 1,156 available incident comparisons matched the injection among 1,224 possible. Rounding left just 543 available, 535 matching.

In 2025 the registered joint robustness threshold and a strict advantage after every one-week omission both held. The paired advantage ranged from 4 to 36 per 200. July supplied 32 of 36 additional successes. For the 228 trials retaining at least three incident labels, joint scoring had 228 robust successes and fractional voting 192. This descriptive subset depends on observed availability. The 2025 count vote trailed by only one raw robust success overall and tied after omitting August. It won by five after rounding.

## Interpretation and limits

A single changed label can create unanimous apparent support at a vertex with just one available neighbor. Fractional voting can then tie even perfect agreement at a node with many neighbors. The count comparison shows why a claim of general superiority from network reasoning would be unwarranted. The joint rule also preserves ambiguity when a node is isolated, whereas both local rules can output unchanged by default. The registered scoring penalizes that abstention.

Selection required strong prior reciprocity and redundancy. Report reconciliation, repeated schedules, loss allocation and differing accounting practices could all influence labels. Week-level erasure is deliberately strict. Apparent performance could change under partial records or correlated timing errors. An unchanged week means no synthetic intervention and has no independent time audit. The tests evaluate a one-hour archival displacement and substitution of one discrete lag, with no estimates of actual event prevalence, metering accuracy or field detection performance. A useful next test would compare these rules on independently adjudicated timestamp histories.

## References and availability

1. de Chalendar and Benson. [A physics-informed data reconciliation framework for real-time electricity and emissions tracking](https://doi.org/10.1016/j.apenergy.2021.117761).
2. [Recording errors in EIA-930 hourly demand and forecast data](https://github.com/Thanh-Van-2001/eia930-quality), code and analyses.
3. Chen, Suh and Goldsmith. [Information recovery from pairwise measurements](https://arxiv.org/abs/1504.01369).
4. Lerman and Shi. [Robust group synchronization via cycle-edge message passing](https://doi.org/10.1007/s10208-021-09532-w).
5. U.S. Energy Information Administration. [Form EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf), FLOW.

[Reproduction instructions](README.md) link the archived inputs, deterministic programs, rights and separate validation. The [search log](sources.md) describes limitations of the prior-work screen.
