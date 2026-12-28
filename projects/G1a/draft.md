# Monthly exposure weighting can reverse an annual flowering comparison when visits shift within months

*Methods note for evaluation. Priority and authorship unresolved.*

## Abstract

We reconstructed head-level activity intervals from 13,626 retained *Echinacea angustifolia* records and simulated two monthly visit schedules across ten pairs of consecutive years. One of 20 comparisons with opposite schedules reversed direction even after weighting visits by monthly exposure. Under every permitted choice of reported early and late endpoints, the 2005–06 full calendar moved later by 0.50–1.05 days while the masked estimate moved earlier by 5.15–5.41 days. This was an adversarial scheduling example involving a small reference shift. None of the other nine pairs produced a robust reversal. We also derive sharp bounds using only sampled activity and a known roster. These bounds identified the sign in two of the 20 primary comparisons.

## Question and study material

Sampling bias in phenology has an extensive literature [1]. We ask whether a correction that equalizes exposure between months can leave even the **direction** of the shift unidentified because of when within a month sampling occurs. The target is the centroid of active head-days. Each active head contributes once for each day of activity. Neither flowering onset nor the number of individual flowers is the estimand.

We used an existing head-level file from English's public echPhenology repository [2]. Of 13,734 records in 2005–09 and 2011–17, 62 had a date outside June 1 through August 31 and 46 failed the ordering restriction. No exact duplicates or unparseable dates were excluded. All twelve retained years exceeded the minimum of 50 records, with 68 to 2,815 rows. The repository's separate 2010 data have a different observation unit. No shift crosses that break.

We assume one inclusive interval per head with start and end in the source-reported early and late ranges. To retain a head, every admissible endpoint combination had to be ordered inside the 92-day calendar. For a central reconstruction, each endpoint was the floor of its range midpoint. The file provides reported dates. Daily activity between dates is modeled, and our simulated missed visits do not document what collectors actually missed.

## Estimators and uncertainty sets

For modeled daily count $z_t$ at day $t=0,\ldots,91$ since June 1, a centroid is $\sum_t t w_t z_t/\sum_t w_t z_t$. Use unit weights for the full calendar, or the month length divided by its visit count on sampled dates and zero elsewhere. Because visits per month are equal within each schedule, the sampled ratio uses weights proportional to 30, 31 and 31 in June, July and August. We also retained the unweighted visit estimate. The weights compensate for the number of days each visit represents. Actual visit dates still determine both sampled activity and time in the numerator. These deterministic masks give unvisited dates no chance of inclusion, so the weighting has no general unbiasedness guarantee.

The [protocol](protocol.md) fixed early visits on days 1, 8 and 15, and late visits on 16, 23 and 30. The denser comparison used days 1, 8, 15 and 22 versus 7, 14, 21 and 28. Each design includes both chronological orders and both same-schedule controls for each year pair. Positive differences mean later activity in the second year.

**Source uncertainty.** For each feasible interval of each head record the pair $(P,Q)$ of its weighted date sum and exposure. Envelope calculations vary endpoints independently across heads. If all heads can simultaneously have zero exposure the sampled estimate is uncertifiable. Otherwise, at a candidate ratio c choose for each head the interval minimizing $P-cQ$. Add the resulting numerators and denominators and update c to their ratio. For maximization reverse the choices. This is a finite application of fractional programming [3]. The summed minimum is zero exactly at the lowest attainable centroid, since every feasible total denominator is positive. After the first update c is feasible. If the residual is nonzero the next feasible ratio strictly improves, so finitely many choices guarantee termination. Grouping identical choice sets and multiplying by their counts preserves attainment. All comparisons used exact integer or rational arithmetic.

**Visit-only uncertainty.** Separately take just the known head roster and the simulated binary visits. For any seen head, its start must follow the preceding negative visit and be no later than the first positive. Its end lies between its last positive and the day before the next negative. At the window edges use the calendar limits. An unseen head can occupy any nonempty interval containing no visit. These conditions are necessary and sufficient by contiguity. The same extremization consequently gives sharp endpoints using only first/last-positive frequencies and unseen counts. A looser baseline permits independent optional activity on every unvisited head-day, requiring a positive total. To minimize the centroid for fixed optional mass, fill earliest days first. While filling a single day, the ratio is monotone or constant, so whole days suffice to find the extreme. Reverse for the maximum.

Across two years the smallest possible difference is the newer minimum less the older maximum, with the opposite choices for the largest. The bounds are sharp under independent feasibility across years. For a robust reversal we require strictly opposing signs of the entire source-based ranges for full and sampled shifts. This suffices under any common selection of dates. These are identification limits, not statistical confidence intervals.

## Results

|Visit schedule|Comparisons|Midpoint reversals|Robust reversals|Sign identified from visits|
|---|---:|---:|---:|---:|
|Three per month, opposite|20|1|1|2|
|Three per month, same|20|0|0|1|
|Four per month, opposite|20|1|0|15|
|Four per month, same|20|0|0|15|

No estimates were undefined or tied in these designs. The unweighted approach gave the same reversal counts. No midpoint reversal involved shifts whose magnitudes were both greater than one day. The contiguous visit-only intervals were strictly narrower than the independent-day alternative in every comparison. Yet in 18 of the 20 primary comparisons they spanned both signs.

The primary reversal occurred with late visits in 2005 followed by early visits in 2006. The midpoint centroid moved from 42.165 to 42.695 days since June 1. The month-weighted estimate instead moved from 46.068 to 40.704 days. The reference shift was +0.5294 days with source bounds [+0.5026, +1.0456]. The weighted shift was −5.3636 days with source bounds [−5.4088, −5.1496]. Unweighted visits gave −5.3194 days. The visit-only shift limits were [−30.6348, +28.8034] days, so the visits themselves would not have certified either sign. In the denser comparison the same years reversed by just −0.0347 days and the sampled source range crossed zero.

![Masked and reconstructed calendars for 2005 and 2006](figure.svg)

**Separately registered follow-up.** After the primary comparison, the lead [specified a sweep](offset-plan.md) of three-visit schedules starting on day j and repeating seven and fourteen days later, with j from 1 through 16. After excluding the four original combinations per year pair, 95 of 2,380 different-start comparisons gave robust reversals. All 95 involved 2005–06. Changing the start from day 12 to day 11 sufficed. None of the 140 new same-start comparisons gave a robust reversal. The prediction of a robust reversal in a different year pair failed. This reuses the panel and is not an independent field replication. [Full follow-up](offsets.csv).

## Verification and scope

Exhaustive checks included 27,783 ordered trials on six days for masked activity and 18,375 ordered endpoint-box trials on four days, including 2,790 allowing zero sampled exposure. An [independent review](review.md) used rational bisection. That check exposed an initial August weight of 30 instead of 31 in our implementation. We corrected the month length, reran all comparisons and verified every annual weighted result and both sets of bounds across 48 annual schedule rows. The three primary prediction outcomes did not change.

This is a counterexample for a particular activity measure and input panel. Unequal yearly rosters, exclusion of uncertain or out-of-window heads and unknown within-head daily intensity limit ecological interpretation. An independent head roster and perfect detection may be unavailable. Changing the schedule altered both spacing and number of visits in the denser comparison, so gains cannot be attributed to visit frequency alone. The fraction of reversals in this fixed design has no interpretation as a field prevalence. The next test should use independently counted daily activity, documented visit effort and a separate site or species. A methods note for *Applications in Plant Sciences* or *Methods in Ecology and Evolution* would need that broader validation and a fuller priority review.

## Sources

1. [Chapman et al., Unbiased inference of plant flowering phenology from biological recording data](https://doi.org/10.1111/bij.12515).
2. [English, echPhenology, pinned source revision](https://github.com/lydiaPenglish/echPhenology/tree/27fbef5aadfbb9ca1d52b206103d4c45291caffa).
3. [Dinkelbach, On Nonlinear Fractional Programming](https://doi.org/10.1287/mnsc.13.7.492).

[Data and search ledger](sources.md) · [Reproduction](reproduce.md) · [All contrasts](shifts.csv)
