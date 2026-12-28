# J1 independent assessment • 2026-12-28 UTC

I examined only protocol.md and inputs/events.csv before checking the hypotheses. Run `python3 -B independent_review.py` here. I used exact fractions of the supplied magnitude strings, retaining the archive decision flags. This check does not independently establish upstream catalog selection or the within-cell reporting process.

## Independent support test

All ambiguous events touching a proposed modal bin can be assigned to it without impairing its win. The remaining ambiguous events need capacity in one of two adjacent bins. By capacitated bipartite matching, feasibility requires every contiguous bin interval to have enough residual capacity for the edges entirely inside it. This suffices because every set of bins is a union of disjoint intervals and no edge can bridge a missing bin. A singleton checks fixed overload. For each index take fixed count minus allowed count, plus the positive part of the preceding maximum interval deficit plus the crossing edge count. A positive result anywhere certifies infeasibility. Reset on the target.

All 19,682 nonempty five-bin tests matched exhaustive splits. Global left/right policies miss available modes in 13,614 cases. In 4,684 cases the support is noncontiguous.

## Monte Carlo and field results

The independent synthetic stream gave 361 changes out of 2,000 (18.05%, Wilson 95% bounds 16.43–19.80%). Counts by signed bin shift from −3 through +4 were 6, 40, 103, 1,639, 169, 33, 9 and 1. Mean signed magnitude change was +0.00325. All direct modes remained in support.

Five all-type pairs qualified. Ferndale had only 23 late events. El Mayor, Napa and Ridgecrest admit both signs under independent completions. No all-type pair reversed strictly between all-left and all-right. El Mayor changed from −0.3 to zero. With actual reported decimals, its paired half-up, half-down and half-even differences are 0, −0.3 and +0.2 respectively. There were three eligible ML-only comparisons. El Mayor and Ridgecrest allow both signs and El Mayor changes from −0.1 to +0.1 under the matched global policies. That sensitivity does not rescue the failed primary policy prediction. All eligible baseline differences are supported.

The independent completion envelope can require different directions for observations with the same report. It need not resemble a common catalog processing rule. The synthetic measurement artifact under the specified detection model and the field envelope are different estimands. No detection history or physical threshold is inferred.
