# H6 • Correcting a failed lower bound for long bins

2026-12-28 UTC, after seeing all 300 [class checks](classes.csv). The submitted first formula missed the critical-bin LP in 36/300 cases by as much as 0.25. All mismatches had H<2g and 1/2<q<1. The submitted slopes attain their claimed scores, but do not minimize the actual maximum there. The earlier prediction assumed the largest bin rate was at least the full flank average when no overshoot was forced. This fails for long overlapping bins with a common center. No changes to the original outputs.

With p=g/(g+H), let h=3p−1. Retain the original proposed sharp minimum for p≤1/3 or q≤1/2. For p>1/3 and q>1/2, predict instead

> 1+h(1−q)(1−2q).

Use slopes 3p at both endpoints of each scored flank and 1 at other knots. Seek the lower bound by comparing leftmost and rightmost bin rates and splitting by which flank endpoint slope is larger. For q≤1/2 also use the central bin. Prove or refute attainability on the entire chronology. The two orientation-specific PCHIP results are a separate question.

As a new deterministic check use g=1 and p from {1/20,1/7,1/4,33/100,1/3,34/100,2/5,3/5,4/5,19/20,1}. For each test every q=j/64, j=0,…,64. Retain duplicates with previously tested parameters as regression cases and flag those rows. Compare exact extrema of the cubic fit numerically and the sampled LP with critical bin to the corrected expression, tolerances 1e−9 and 1e−7 respectively, under the same setup as the [class plan](class-plan.md). Check all segments monotone. Use exact fractions to evaluate endpoint-bin and center inequalities for p≥1/3 and slopes m,v in {0,1/8,…,4} with v≤3p, even without demanding feasibility of every such pair. Check the corrected values against the archived class LP too. Any discrepancy suspends the corresponding claim.
