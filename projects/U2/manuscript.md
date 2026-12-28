# When can a common spending calendar explain a diary-week difference?

Research note · 28 December 2026 · Draft for methods review, potentially Journal of Official Statistics

## Abstract

An attempt to bound calendar confounding in U.S. Consumer Expenditure Diary data failed its prospective two-period test. The 2006–11 holdout had no sufficiently populated chains of consecutive starts after requiring paired week dates seven days apart. Only 2.8% of valid pairs met this spacing. At most 17.7% of that subset had expenditure entries in both weeks, compared with 91.6% at other spacings. We derive a sharp calendar allowance and weights minimizing its sum with a conditional sampling allowance among designs giving equal mass to successive dates in each chain. In 2001–05, effectively a pre-2004 sample, first-week entries exceeded second-week entries by 0.89 on a weekly count capped at 30. The combined allowance was 0.77. A separately planned 1998–2000 check also cleared the bound. Doubling the variance proxy erases both positive lower limits. The date discontinuity constrains reuse of the method. The residual cannot identify reporting fatigue.

## Why a calendar check?

Tucker's [1992 study](https://www.bls.gov/cex/research_papers/pdf/tucker-estimation-of-instrument-effects-on-data-quality-in-ced.pdf) and [format comparisons](https://www.bls.gov/cex/research_papers/pdf/tucker-effects-of-format-change.pdf) already examine first-week effects. A spending shock in a given week can raise first-week expenditure entries for one group and second-week entries for the group starting a week earlier. A pooled difference gives unequal weights to those groups. Can staggered starts cancel even an irregular common spending calendar? That question requires credible window dates. We tested both the calculation and the availability of that design.

## Sample and target

U.S. Department of Labor, Bureau of Labor Statistics (BLS), Consumer Expenditure Survey, Diary Survey, 1998–2011, public use annual archives. [Definitions, related literature and source links](sources.md) accompany [reproduction instructions](README.md). For each prespecified block of annual files, strip the last week digit from NEWID in memory and require exactly one FMLD observation for each week, agreeing with WEEKI. Require valid STRTYEAR, STRTMNTH and STRTDAY dates, the first inside the block, separated by exactly seven days in order. Boundary pairs split across archive blocks may be lost. Count EXPD rows by full key. Count absent rows as zero. Use no amounts or household characteristics. ALLOC zero indicates cost neither allocated nor topcoded. Such rows need not be unedited transactions. For primary weekly count N among these rows, set Y=min(N,30)/30 and D=Y₁−Y₂. The cap limits influence and fixes the range.

For each occupied first start s, conditional on the paired design, model the expected average D as

    τ_s + f(s) − f(s+7),     max f − min f ≤ 1.

The same calendar component f applies across cohorts. It can include holidays, payday cycles and trends common on this scale. A stable additive unit effect cancels. The target Σ p_s τ_s depends on the date weights. Composition, time in survey, editing or differential pay cycles can enter τ_s. Without the range bound, even a constant τ is confounded with trend. Adding c to τ and c·s/7 to f(s) leaves all expected differences unchanged.

## Sharp allowance and conditional optimum

For nonnegative date masses p summing to one, fill missing dates with zeros. The weighted calendar contribution has coefficients p_s−p_{s−7}, summing to zero. Its maximum under the range constraint is

    A(p) = ½ Σ |p_s − p_{s−7}|.

Set f to one on positive coefficients and zero elsewhere to attain it. This is sharp for the calendar functional alone. On each maximal run of occupied dates seven days apart, positive increases from zero must reach at least the largest mass. For run j of length L_j and total mass w_j this gives at least w_j/L_j. A constant mass per date attains that value by telescoping. Thus the smallest calendar allowance alone is the reciprocal longest length, potentially concentrating on relatively few units.

Keep runs with at least 50 paired units and assign each date in run j mass w_j/L_j. Divide each date mass equally among its n_s units. If units are conditionally independent and D ∈ [−1,1], [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) gives the one-sided sampling allowance R at level α. With a_j=1/L_j and b_j=Σ_{s in j}(1/n_s)/L_j²,

    R = C √(Σ b_j w_j²),     C = √(2 log(1/α)).
    Lower limit = observed weighted D − Σ a_j w_j − R.

Use α=0.025 per original period. The union bound covers the two prespecified tests under the assumptions. Let T solve Σ (T−a_j)₊²/b_j=C². The left side increases strictly from zero above the smallest a_j and is unbounded. Then

    T − Σ a_j w_j ≤ Σ (T−a_j)₊ w_j ≤ C √(Σ b_j w_j²)

by Cauchy–Schwarz. Set w_j proportional to (T−a_j)₊/b_j for equality throughout. This minimizes A+R in the stated chain class, using counts alone. General balancing weights and bias tradeoffs have an extensive [precedent](https://arxiv.org/abs/2203.09557). No optimum over all date weights or joint sharp confidence interval is claimed.

## Results

The [original test](protocol.md) required at least 5,000 positive-weight units and a positive lower limit in both periods. The [freeze](freeze.md) preserved the design after detecting a date break. A distinct [earlier comparison](early-plan.md) added a 90% spacing threshold. The holdout was run first.

| Files | Valid pairs | Seven days | Active units | D | A | R | Lower |
|---|---:|---:|---:|---:|---:|---:|---:|
| Development 2001–05 | 36,773 | 22,990 | 22,716 | .02969 | .00631 | .01947 | .00391 |
| Holdout 2006–11 | 40,468 | 1,142 | 0 | — | — | — | — |
| Earlier 1998–2000 | 20,137 | 20,137 | 20,137 | .03173 | .00639 | .02058 | .00475 |

![Reported spacing collapses in 2004. Two earlier comparisons exceed conditional allowances.](figure.png)

**Figure 1.** A splits development by first reported start year. B uses complete analysis blocks, rescales D and allowances by 30 and shows observed first-week excess separately from the two components of the threshold.

The original forecast failed. Even before the minimum run size, the unweighted holdout difference of −.06976 faces a calendar allowance of .67513. It gives little evidence on the direction of the residual. The two feasible windows each have seven active runs. Among all exact pairs the unweighted differences are .02972 in development and .03153 earlier, with calendar allowances .14476 and .15827 respectively. Equal date weights on retained runs yield positive limits .00341 and .00469. Concentrating on the longest run yields −.03650 and −.03052. The principal improvement comes from balancing calendar dates. Optimizing across runs adds little here.

At α=.05/3 with unchanged weights the two available limits are .00286 and .00365. This sensitivity does not remove adaptive period selection. At original α, additional cohort-specific biases of just .117 and .143 capped entries would erase the respective margins. The [variance proxy](sensitivity.txt) need rise by factors only 1.44 and 1.52 to reach zero. Doubling or quadrupling the variance proxy makes both limits negative. The [independent check](review.md) reproduced the optimization on the supplied aggregates.

### Controls

The normalized fixed-weight differences were as follows. All outcomes other than cap 30 are descriptive.

| Score | Development | Earlier |
|---|---:|---:|
| Cap 10 | .01612 | .01926 |
| Cap 60 | .03024 | .03473 |
| All rows, cap 30 | .02656 | .02807 |
| Distinct unallocated, non-topcoded codes, cap 30 | .03254 | .03449 |
| Any such electricity or natural gas row | .03281 | .02690 |

Cap 10 clears neither threshold. The utility indicator also declines, which weakens a story limited to forgetting small discretionary purchases. Recurring payments may move with billing schedules. A zero utility difference cannot be assumed. The limits for multiple controls carry no simultaneous guarantee.

### Date quality

Among 22,604 valid pairs in 2001–03 every start difference was seven days. In 2004–05 just 386 of 14,169 qualified. BLS documentation describes consecutive weeks. It does not establish that the released fields can recover their true starts across vintages.

A [later diagnostic](spacing-plan.md) tested whether both weeks had any EXPD rows, regardless of adjustment status. Before 2004, 93.4% of earlier and 93.2% of development exact pairs did. At other spacings the rates were 94.0% in 2004–05 and 91.6% in 2006–11. The predicted below-10% share among exact pairs failed in both post-break windows. The [holdout margins](hold-log.txt) still imply a strong ceiling. Of 1,142 pairs, 940 had no first-week rows, so at most 202 could have rows in both weeks. The test and that ceiling place the proportion between 10% and 17.7%. Detailed cells are withheld to prevent differencing. Identical reported dates and eight-day differences had dual-entry shares of 95.7% and 94.7% respectively in the [holdout](hold-spacing.csv). Treating either spacing as seven days would require independent field validation.

## Limits and implications

These are unweighted public-file diagnostics with a deliberately reweighted calendar target. Survey clustering, unequal selection, zero spending, omitted entries, date recoding and changes in processing could all matter. In particular, an empty expenditure file for a week need not mean nonresponse. Conditioning on dates tied to entries can itself select unusual diaries. Even the pre-break dates could be assigned mechanically. A shared bounded calendar cannot represent every interaction of household behavior with start time. The conditional lower limits provide no design-based population inference or causal estimate of underreporting.

A practical requirement for extending this design is documentation of the mapping from reported dates to actual diary windows, including how weeks without expenditure rows are treated. An independent sample with validated starts and survey-cluster information would allow a stronger test. Until then the discontinuity and sensitivity to dependence limit the empirical claim to these releases.
