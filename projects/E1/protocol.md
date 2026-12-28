# E1 • prospective tests • 2026-12-28 UTC

Algebra only so far. Interpolate interior phase between retained endpoints. On N frequency increments partitioned into blocks b (b−1 missing phases), use circular overlapping contrasts of adjacent m-sample sums. Assume fixed mask, common mean, identity covariance. Let L(m) be expected loss of summed squared contrasts from complete 2mN. Known maximum block bound B, N≥3B, 1≤m≤B.

1. Predict L(m) sums (b²−1) − 8 S(b−m)/b + 2 S(b−2m)/b over blocks, S(t)=(t³−t)/6 for positive t and zero otherwise. Block permutations preserve L. Require a contrast at fixed missing count.
2. Recover histogram from L(1)..L(B) and N. Subtract resolved larger blocks from L(B)−L(b−1), divide by 8/b to recover count at b≥2, infer singletons by mass. Any exact mismatch fails corresponding prediction.
3. Predict two distinct histograms with identical missing count, octave losses (1,2,4,8) and saturated loss but a different intervening loss. Search sorted nonsingleton multisets of sum ≤60 and b≤12, padded to N=60. Report first collision by increasing sum then lexicographic order or failure. Confirm witness by direct phase impulses. No claim about minimal N.
4. Check 1 and 2 on every ordered composition at N=6..13 with B=floor(N/3) and every sorted partition of 24 with B=8, respecting bound. Use cumulative phase impulses, endpoint interpolation and differencing. Archive exact losses, compare independent implementation. Include complete and single-gap controls. For sensitivity at N=24 compare (4,2,1×18) versus (4,1×6,2,1×12), m=1..8, ordinary windows with white noise and circular windows with periodic MA(1) coefficient 1/2. Expect order dependence at some scale in each. Report failures.

Report maximum absolute errors, counts and exact effects. No random draws, statistical tests or instrument data. Assess perturbations separately. No claim of inversion from one realization.

### Pre-data indexing correction

On checking the triangular algebra before writing code, S(1)=0 and S(2)=1. The pivot above was one scale late. Use L(B)−L(b−2) at b≥3, then use residual L(B) divided by 3 for b=2. This also predicts that scale B−1 suffices as the plateau for B≥2. Keep the original text to document the failed indexing argument. No evidence has yet been generated.
