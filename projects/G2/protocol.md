# G2 • Repeated telescope outages and finite exposures

Prospective protocol, 2026-12-28 UTC. Algebra only. No enumeration yet.

## Target

Can a fixed repeating acquisition mask distinguish two periodic box-shaped transit models in noiseless, indefinitely repeated data when depth and stellar baseline are fitted separately? Fix one tick grid. Transit durations d and exposure length e are positive integers no longer than either period, with d strictly shorter. The trial periods p < q use starts at phases i, j respectively. The observing schedule starts an exposure at times w+nW for all nonnegative n and each w in a nonempty subset of 0,...,W−1. Starts may overlap in this mathematical design. Integrated decrement is the number of in-transit ticks in [t,t+e), proportional to mean dimming since e is fixed. An alias requires equality after a common affine transformation between the two predictions with strictly positive slope. Distinguish two flat records from a nonconstant alias. Disallow slope zero. Constant baselines and strictly positive free depths represent the fitted flux models. The goal is structural identifiability, not detection under noise.

For P=p/gcd(p,W), Q=q/gcd(q,W), c=gcd(P,Q), predict the following compressed test. For each w and each k modulo c, gather all p-template exposure values at n=k mod c over 0≤n<P and all q-template values at n=k mod c over 0≤n<Q. Both sets must be singletons. All resulting pairs must lie on one line of strictly positive finite slope, including a line through a singleton. Otherwise distinguishable. A rival test checks only the within-class condition, neglecting globally fitted depths. A second rival uses one-tick exposures as a proxy for any duration.

## Confirmatory finite test

Enumerate every W=2..6, every nonempty mask, 2≤p<q≤9, d=1..min(2,p−1), e=1..min(3,p) and all i=0..p−1, j=0..q−1. No stochastic input. Compare classifications (flat alias, nonconstant alias, distinguishable) with direct tick integration through lcm(p,q,W) ticks and exact integer affine residuals. The compressed test should use separately coded cyclic interval overlap and a distinct positive-affine check. Report totals by e, disagreement count, number passing the within-class condition alone but failing the full test, and transitions from e=1 to each longer e at fixed remaining parameters. Preserve examples including masks with exposures that do not overlap if possible.

Predictions and failure criteria:

1. Any discrepancy between the two implementations fails the algorithmic prediction. For full masks, d<p and e<p, distinct periods should be distinguishable. Flat cases with e=p remain in the enumeration as boundary controls.
2. At least one within-class false positive should occur. Report a witness or mark the rival comparison failed.
3. At least one *nonconstant* alias at e=1 should be resolved by longer exposure, and at least one distinguishable pair at e=1 should become a *nonconstant* alias at longer exposure. Mark each missing direction failed independently. A flat alias does not count. Separately flag whether such examples survive a ban on overlapping exposures (including wraparound).
4. For a stress test use W=7, w in {0,3}, p=1009, q=1013, d=2, e=3, i=j=0. Compare theoretical counts of indexed single-template samples in the unshortened grouped scan versus paired samples of a direct scan, and verify classification with both codes. No wall-time speedup claim.

The grid is an exhaustive test over specified inputs, not a sampling distribution. Counts are descriptive and not inferential. No significance tests, fitted population rates, random seeds, observational catalogs or learned hyperparameters. The theorem will require proof beyond the finite test. Continuous epochs, uncertain durations, barycentric timing, variable integration, limb darkening and finite mission length are out of scope. A follow-up on one such perturbation must be labeled separately.
