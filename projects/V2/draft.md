# What remains to forecast in September? A real-time archive check of US food-at-home inflation ranges

## Abstract

An annual forecast can improve as observations replace predictions. We compare the US Department of Agriculture's 2009–22 Food at home forecast range midpoints with frozen January price paths updated only by observed index levels. Mean absolute annual error fell from 2.367 to 0.635 percentage points by September. A hindsight mixture of three mechanical paths achieved 0.828. The September advantage reversed on omitting 2022, defeating the registered robustness prediction. In a follow-up, carrying the August index forward and rounding annual inflation to half points gave 0.244. This adaptive comparator stayed ahead under one fewer release, every single-year omission and arbitrary year-specific rounding origins. Its advantage largely predates 2020. These results evaluate legacy midpoint accuracy. ERS published ranges, deliberately limited revisions and adopted a different procedure in 2023.

## Question and comparison

[Fixed-event revisions](https://doi.org/10.1016/j.ijforecast.2013.04.002) and the changing width of [forecast intervals](https://arxiv.org/abs/2210.13562) are established problems. [USDA Technical Bulletin 1957](https://www.ers.usda.gov/publications/104490) describes simulation of unobserved prices, contrasts forecast methods and evaluates the old rounded ranges by distance outside them. A midpoint is our scoring convention. The bulletin's discussion of infrequent revisions suggests that this convention may penalize stability sought by the publisher.

The missing object for a mechanical comparison is the agency's unpublished January monthly path. We construct a transparent class of paths sharing its annual midpoint. We give this class the benefit of hindsight, ask whether published revisions still help and separately test an adaptive persistence rule. The oracle bounds this class alone. An unrestricted monthly path with a given annual average can assign very different totals to the final months.

## Records and information dates

The [registration](protocol.md) specified the September Food at home comparison before scoring. [ERS](https://www.ers.usda.gov/data-products/food-price-outlook) distinguishes original estimates from pre-2023 simulated forecasts. We use the contemporaneous legacy ranges reported in its previously published file. The [BLS archive](https://www.bls.gov/bls/news-release/cpi.htm) supplies the national unadjusted CPI-U series in each reference month's own release. We use the exact mean of twelve printed monthly levels. Annual changes can differ slightly from published rounded figures.

The 204 releases from January 2008 through December 2024 supply 612 index levels across three categories. All 609 adjacent overlapping entries agreed. Correction notices reviewed concerned other tables or products. Previous December and all intervening releases met the registered cutoffs by the 22nd of January and of the issue month respectively. All 14 legacy years qualified. The typical ERS publication day is the 25th. Exact internal data freezes remain unknown. The alternative timing withholds the most recent release from the comparator and from the implied remaining calculation while retaining the published annual midpoint. This changes the information set without changing the annual forecast error.

## Decomposing a forecast

Write C for the prior year's mean index, pⱼ for its monthly path and F for annual inflation in percent. Its implied level is T(F)=C(1+F/100). Given observed index sum O and r unobserved months, the remaining average implied by F is

    R(F) = [12 T(F) − O]/r.

If A is the actual remaining average, the remaining error in percentage points of C is 100|R(F)−A|/C. Multiplying by r/12 gives the annual absolute error exactly. Apply the same transformation to endpoints. In September at nominal timing r=4, so a one-point annual range spans three points on this scale.

Let T denote the January midpoint level. For month j=1,…,12 freeze three paths, each with annual average T.

| Path | January projection |
|---|---|
| Flat | T |
| Proportional | pⱼ T/C |
| Ramp from December | p₁₂ + j(T−p₁₂)/6.5 |

Replace only observed months with actual prints. Each year's oracle uses the convex mixture minimizing absolute error after the fact. Projection of A onto the interval spanned by the three remaining averages gives that optimum. Unlike this bound, carrying the last available price through the year changes the future path using new data. It is adaptive even though it requires no fitting.

## Primary results

All means weight years equally. Positive residual means that the September midpoint improves upon the comparator. The filling component is January error less comparator error. Together filling and residual sum to the 1.732-point annual decline.

| September comparator | Remaining MAE | Annual MAE | Filling or adaptation | Residual |
|---|---:|---:|---:|---:|
| Flat | 2.997 | 0.999 | 1.368 | 0.364 |
| Proportional | 3.044 | 1.015 | 1.352 | 0.380 |
| Ramp | 3.741 | 1.247 | 1.120 | 0.612 |
| Hindsight mixture | 2.485 | 0.828 | 1.539 | 0.193 |
| Carry August | 0.492 | 0.164 | 2.203 | −0.471 |
| Published midpoint | 1.905 | 0.635 | — | — |

The midpoint beat each individual frozen path in the mean after any one deletion. It beat the mixture in eight of 14 years. The mean remaining-error gain against the mixture was 0.580, with single-year omissions from −0.090 (dropping 2022) to 0.765. Thus the registered prediction fails. Gains averaged −0.412 in 2009–19 and 4.216 in 2020–22. With July as last available month the gain was 0.978, minimum omission gain 0.303. Letting the oracle also choose within January's full range lowered its nominal remaining MAE to 1.978. Optimistic and pessimistic choices within the later range gave 0.621 and 3.405. These are sensitivity bounds, not implementable forecasts.

![Paired annual errors in the two comparisons](paired.png)

*Figure 1.* Food at home in September. Each positive bar favors the first rule named. Gray shading marks 2020–22. Left, the 2022 advantage drives the primary comparison. Right, the adaptive benchmark performs best before the high-inflation period.

## Follow-up on reporting precision

We [specified this sensitivity](precision-plan.md) after seeing unrounded carry win in 13 of 14 years. It reuses the same observations. The USDA bulletin describes rounding to half points, although calendar 2017's September midpoint of 0.25 is an exception to a zero-origin grid. We round carry's **annual** forecast to the nearest half point, breaking ties away from zero. ERS midpoints are retained as published.

| Last price | Rounded carry MAE | Wins / ties / losses | Minimum gain with one deletion | Coverage of carry range |
|---|---:|---:|---:|---:|
| August | 0.244 | 10 / 3 / 1 | 0.306 | 13/14 |
| July | 0.280 | 10 / 2 / 2 | 0.267 | 12/14 |

Gains are reductions from 0.635 annual percentage points. Symmetric carry ranges use each published width. Six of 14 ERS ranges contained the annual outcome. Coverage describes those intervals without assigning probabilities. Against a hypothetical ERS point moved up to 0.25 pp toward truth each year, rounded carry still gained at least 0.043 pp across deletions and timings, rounded to three decimals.

For a common unknown grid origin, nearest-bin indices switch at half-step offsets. Between switches total absolute error is convex in the origin, hence its maximum lies at a boundary. We allow each tie to choose the worse bin. The minimum annual gain across both timings and omissions was 0.212 pp under this test. With a different arbitrary origin each year, the maximal error is unrounded carry error plus half the step, attainable by placing each raw forecast at an adverse tie. Consequently strict dominance holds for all such choices exactly below twice the smallest unrounded mean gain. That boundary was 0.605954 pp, giving 0.052977 pp minimum gain at step 0.5. A full-point step does not enjoy this guarantee.

These are different challenges. We do not combine favorable ERS movement and adversarial carry phases into a joint guarantee. The [independent review](review.md) reproduced the main annual decomposition and precision arithmetic.

## Scope and counterexamples

Nominal half-point carry gained 0.498 pp over the published midpoint in 2009–19 and lost 0.001 pp in 2020–22. Its nominal gains in September for All food and Food away from home were 0.245 and 0.202 pp. The June away-from-home comparison reversed (loss of 0.009 pp). The categories overlap and repeated issues share outcomes. The other comparisons are descriptive and provide no independent replication.

[ERS changed methods in January 2023](https://www.ers.usda.gov/data-products/food-price-outlook/update-and-revision-history). In a separate 2023–24 check the September midpoint had annual MAE 0.086, compared to 0.093 for unrounded carry and 0.105 for tenth-point carry. ERS also regenerated early 2023 historical estimates. Restoring original January and June entries changed one upper endpoint and no midpoint, leaving adaptive comparisons unchanged. Two years cannot distinguish a methods effect from economic conditions.

The old ranges may reflect deliberate revision restraint, expert judgment and data delays. We did not observe internal forecasts. The study does not establish a causal effect of updating or show that observed-month filling alone explains all improvement. It identifies sensitivity to an exceptional year under a specific frozen class and shows that precision alone cannot account for persistence's legacy midpoint advantage. Independent evaluation over more years under current methods would be needed for policy use. A possible outlet after broader replication is the *Journal of Agricultural and Applied Economics*.
