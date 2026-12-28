# AB1 • Equal-brightness eclipse timings after a missed onset

28 December 2026. Literature and preliminary analytic derivation only. The actual Sun has a diffuse limb. The primary target is the offset of a stipulated sharp start of a monotone intensity transition. Do not identify this offset with the conventional inflection-point radius. The test concerns synthetic local parallel layers in emergence and excludes first-light information, which would trivialize onset under a strictly increasing response. Lunar projection, normal rates and relative throughput are known, and both channels share the same unknown strictly increasing response applied after integration.

## Model and proposed result

Measure normal progress x in units of a transition width H. Normalize plateau brightness to one. Brightness is the CDF of an arbitrary probability distribution X supported on [c,c+1] with at least η>0 mass at c. Increasing c delays the stipulated contact. For known valley width equal to derivative of an increasing area law A(s), the integrated signal is E[A((x+U−X)₊)], where U is uniform on [−h,h]. Each h is known and may differ by valley. Use c in [0,1], h≤.10, x>2.10. Compare a wedge A₁=s² with either an unequal wedge A₂=2s² or a curved-wall valley A₂=s³/2. Consider exact pairs (x,y) at which their brightness readings coincide, with distinct y. One channel alone is the uncalibrated control. Predict three pairs determine the first two moments in the wedge case, five pairs determine three in the curved case, and no further late samples can distinguish matching moments. These are sufficient counts, with no minimality claim.

Predict that contacts 0 and d, 0<d<1, can give exactly identical late observations if and only if η does not exceed

* two wedges, 1/(1+2d)² for d≤1/2 and (1−d)/2 otherwise,
* wedge plus curved valley, (1−d)³/(1+3d)².

Seek sharp witnesses and polynomial obstructions. Test the generalization for A₂=sⁿ/2 with odd n≥3, using 2n−1 pairs and conjectured bound 2/(1+Tₙ((1+d)/(1−d))) with Tₙ the Chebyshev polynomial of the first kind. The n>3 models are mathematical sensitivity checks, not asserted typical lunar geometries. A counterexample defeats the corresponding claim.

## Tests

Use d=1/100, 1/20, 1/10, 1/5, 1/3, 1/2, 2/3, 4/5. Check witness moments exactly for n=2,3 and to 50-digit accuracy for n=5,7. Independently maximize the lesser of the two endpoint masses by LP over discretized measures on each support with 120 equal subintervals, then 600. For the finer run augment with extremal nodes. Demand agreement of the augmented LP with the bound within 1e−7 for n=2,3 and report conditioning for n=5,7. Grids alone are not upper bounds. Report maximum hidden d for η=.25,.50,.75,.90. Verify convolution against direct integration, and the crossing equations with strictly increasing transforms (identity and log(1+signal)), at y equally spaced from 4.5 to 6.5 inclusive, using the stated pair counts for each n and half exposures (0,0), (.05,.10), (.10,.05). Compare high-precision signal and equality residuals at tolerance 1e−30.

To test vulnerability to differential timing or viewing errors, take the n=2 extremal alias worlds at d=1/10,1/5,1/3 and test the additional n=3 valley with five y values as above and h=(.05,.10). Compute the smallest per-world independent first-channel displacement budget for the two lists of x values to overlap at those fixed y. Express the result in H units. This is a witness-based sensitivity with fixed observing schedule, not an upper bound on uncertainty across all profiles. Archive the design before computing values. A reviewer receives formulas and cases before outcomes. No empirical profile, detector calibration or timing precision is inferred.
