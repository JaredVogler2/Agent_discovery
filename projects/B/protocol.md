# B1 prospective protocol • 2026-12-28

Algebraic exploration only. On a circular series of N independent zero-mean unit-variance frequency samples, fixed gaps without adjacent gaps are replaced by the mean of neighbors. For all N starts take half the mean squared difference of successive m-sample averages. Calculate expectation exactly by summing this quadratic statistic over unit impulses. Complete baseline 1/m.

For N>4m and m>=2 predict filled/complete expectation ratio
1 + ((3m-6)G + (m-3)P)/(2mN)
where G counts gaps and P counts clockwise distance-two gap pairs. The rival ignores P. Confirm on all admissible masks N=9..17 and all eligible m. Fail on any nonzero exact residual. Compare maximum absolute error of both predictions by m and include empty, single, alternating and wraparound cases when admissible. Predict same-G contrasts negative at 2, zero at 3 and positive at 4 as P increases. Require all three contrasts. Independently replicate via covariance or coefficient calculations. Resolve discrepancies before reporting.

Sensitivity on N=24, m=2..5 for zero-based masks {4,6}, {4,10}, {0,2}, {0,8}. Compare ordinary nonwrapping windows (still periodic interpolation) and circular moving-average noise x[t]=e[t]+a e[t-1] with a=±1/2 and periodic iid innovations. Normalize to corresponding complete expectation. Expect at least one failure of white circular formula in each extension. Seek boundary-aware and correlated generalization. No statistical tests, no stochastic simulation or seeds.
