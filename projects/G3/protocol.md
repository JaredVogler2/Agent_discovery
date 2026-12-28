# G3 • Four-day wet counts at fixed rain frequency and spell count

2026-12-28 UTC, before empirical enumeration. Algebraic exploration builds on [F1](../F1/sources.md). No sequence experiments have been performed for G3. The two colors can equally be treated as a one-dimensional binary lattice at fixed occupancy and interface count. We want sharp attainable limits on local number variance using those two summaries alone. This is a deterministic information-loss question. Neither climate observations nor independent random trials enter the proof or the proposed test.

## Prediction

For a mixed circular binary record of length N≥4 with M ones and R one-runs (also R zero-runs), let H be the sum over all N starts of squared counts of ones in four positions. Then variance over uniformly sampled starts equals H/N−(4M/N)². Predict

    H = 16M − 20R + 2(4S + T − A)

where S, T count runs of length one, two across both colors, and A counts adjacent singleton pairs around the cyclic run list, including both edges when the list has length two. Constant words use H=16M. Run autocorrelation theory is prior work. The candidate advance is the following sharp endpoint rule, including the adjacency correction.

For each color with count C (M or N−M), choose singleton count s, doubleton count t. Compute one pair per color for each endpoint.

- For minimum H, choose s=max(0,2R−C), t=max(0,3R−2s−C). For the two singleton counts x,y set A=2 min(x,y)−1{0<x=y<R}.
- For maximum H, choose s=R−1{C>R}, t=R−s−1{C>2R−s}. Set A=2 max(0,x+y−R)+1{x+y=R and xy>0}.

Sum the two s and two t to get S and T. A rival relaxation independently optimizes these counts and uses the elementary degree caps 2 min(x,y) and 2 max(0,x+y−R) without unit corrections. Predict strictly tighter endpoints in at least one class on each side. A simpler count-only baseline predicts no spread at fixed N,M,R. Predict nonzero spread for some classes.

## Confirmation

Enumerate every labeled binary word for N=4 through 17, counting all starts directly. Group by N,M,R without discarding rotations. Compare the per-word identity and both proposed endpoints against exact integers. Any mismatch refutes the corresponding prediction. Require every feasible class including constants, R=1, alternating words and complements. Require the mentioned strict comparisons. Record counts, maximum errors, frequency of strict improvements, largest variance span, and witnesses per class. Separately reconstruct attainable endpoints using explicit run placements and verify their means, runs and H. For sensitivity compute the ordinary nonwrapping sum of squared four-window counts on the same words. Predict some rotations differ under ordinary windows, in contrast to circular H. Report a witness or failure. Use deterministic exact arithmetic and standard-library Python. No estimation, p-values, random seeds, missing values or adjustment for multiplicity. Frequencies over this artificial enumeration must not be interpreted as climatological frequencies.

Interpretation fails if survey windows are implicitly circular despite mismatched endpoints or if run counts were defined without the closing transition. Rain thresholds, temporal dependence and data quality would affect any field interpretation. A separate reviewer should check the algebra and raw extrema independently before assessing publication.
