# L3 · Fractional-day translation test

2026-12-28 UTC. The registered rectangular pulse duration calculation has been tested. Inspected file coverage, daily sensor values at cached file edges and missing calendar dates during retrieval. No observational thresholds computed or empirical event masks inspected. No change to the original predictions.

## Why add a test?

A feature moving at a constant speed may cross cell centers at fractional times. Its sampled occupancy can fit none of the integer-delay models. Conversely an ordered succession of hot cells may admit no single speed at all. Derive a compatibility test and report the full feasible delay intervals accounting for censoring by the first and last observed day.

At day t=0,…,D−1 and cell i=0,…,n−1, hot means a+ih ≤ t < b+ih. Allow any real a,b,h with 1 ≤ b−a ≤ 4 days and −8 ≤ h ≤ 8 days per cell. Negative h denotes westward propagation, h=0 denotes simultaneity. These parameters describe threshold crossings only. Require all observed hot and cool bits exactly. Ignore all times outside the event. Project linear inequalities to h with exact rational arithmetic. Keep open and closed endpoints distinct. A never-hot cell can be assigned to end by day zero or to start after D−1, since a width of at least one day precludes a hidden pulse between two adjacent observed days. Validate solutions by constructing witnesses, including feasible interval endpoints.

## Decisive tests

1. Exhaust all binary 3-cell by 4-day masks, including empty and all hot. Compare compatibility and every delay component with an independent enumeration by partitioning the delay axis at all arrangement breakpoints. At a fixed delay the signed observation times t−ih determine which samples an interval can cover. Check every critical delay and midpoint. Breakpoints are intersections of two such times shifted by 0, 1 or 4 days, plus the domain boundaries. Verify endpoint inclusion and witness masks. Reject solver if any disagreement.
2. Exhaust all 3-cell by 5-day masks with at least one hot cell daily, no cell hot on all five days, and each active cell hot in one contiguous run. Count compatibility, direction and exact integer-model compatibility allowing any integer a and h. Predict at least one ordered handoff (as originally defined) possible only with fractional parameters and at least one ordered handoff infeasible even with real parameters. Require strict differences and retain first counterexamples in lexicographic daily integer-mask order. Static h=0 should fail every such profile. Report prediction failures without altering mask size or eligibility.
3. For the six-cell original isolated supported events having ≥3 active cells, report actual compatibility intervals, directions, integer fits and witnesses, including non-ordered events. Keep empirical analysis descriptive because these events may be absent. Apply only to original full transects with no additional margin. No causal interpretation.
