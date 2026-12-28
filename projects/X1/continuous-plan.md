# X1 • From an angle grid to bounds for the continuous optimum

28 December 2026. Follow-up using the same synthetic cases after the registered tests and their two-budget grids. The investigator and reviewer now know the primary results. New numerical outcomes below are pending.

## Claim

On the regular chamber and fixed modes, write H(t) for the maximal progress score at angular budget t, choosing the sign of the log absolute multiplier sum so the initial value is negative and zero means compatibility. Closed-loop direction variables suffice because positive lengths are free. For each pair of adjacent side changes, choose the exterior changes giving the best local score. On an equally spaced side-direction grid of step h in radians let H_grid maximize these reduced scores with the same shared side changes. Predict

    H_grid ≤ H ≤ H_grid + h² Σ M_i / 8

where M_i bounds the magnitude of the log-trig second derivative for the positively signed log term of the reduced transfer at each vertex over the accessible arguments. For positive log-product use the half-sum argument and for negative log-product the half-difference, within t radians of nominal. Use one uniform threshold to round every angle to its two adjacent grid choices, preserving local order, then convexity on one term and a variance bound on the other. Prove rigorously or reject. Explain convergence for compatibility budgets including a sign crossing. Compare the resulting solver with the explicit witnesses and exact sharp optima. No extrapolation to fixed-length polygons for general cases.

## Checks

1. Use all 427 mixed inside-margin records, without selecting on first-pass performance. Bisect using the dynamic grid maximum to find an infeasible lower endpoint and feasible upper endpoint for δ_loop with angular changes in degrees. Prespecify 32 equal intervals (33 choices per edge) with a sensitivity at 8 intervals. Include the explicit fixed-face upper bound if needed. Predict the 32-interval certified width is below 1% of δ_ind in at least 95% of the 427 cases. Report distribution of interval widths and ratios. Report counts where δ_loop/δ_ind is certified above 1.5 and below 1.5, with unresolved cases. No population interpretation.
2. Verify the 32-interval mixed endpoints separately by outward interval evaluation (e.g. mpmath interval functions plus conservative fixed-point endpoints and integer dynamic programming). Verify the sign of H(0), that the whole budget remains in the safe chamber, and report any certification failures counting them against the prediction. Check all 243 sharply solved optima against the numerical brackets, and the lower family against their explicit upper witnesses. For a diagnostic compare the coarse and fine grid bounds and report any inconsistency. No exactness assertion for ordinary floating-point bisection. Require the independent enclosing arithmetic for the stated mixed certificates.
