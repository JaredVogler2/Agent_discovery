# Conditional ambiguity with fixed spectral moments

28 December 2026. After all primary outcomes. The second-order approximation missed its 50% reduction target. Use a new question to distinguish its error from an information limit. Suppose an analyst has coarse spectral means and second moments. Among area reweightings of the **same observed spectral support** that leave these summaries exactly unchanged, how much can the fine-response seasonal difference vary? Including the support and reference masses makes this a conditional best-case problem. It is not a field measurement of mixing or a claim that exact averaging is costly when all spectra are known.

Use all eligible primary 400 m cells from all three panels. Computation fallback if projected wall time exceeds 5 minutes per run is every fourth eligible cell by row-major order starting at the first in each site, fixed for all comparisons. Test raw and individually [0,1]-clipped fine outputs. Each pixel's weight multiplier has range [0,2] about nominal 1. Keep the total weight unchanged. Compute the maximum absolute deviation D of ΔF from nominal under four controls:

1. Common weight per matched two-date history, preserving per-date band means only.
2. Independent weights per date with means and all second moments at each date (no common footprint constraint on weights).
3. Common weights with per-date means and all within-date second moments.
4. Common weights with means and all second moments including cross-date terms.

Predict for the untruncated response in valley and Iowa combined that (a) averaging cellwise radii D for control 3 gives less than half the average absolute seasonal error remaining after the primary covariance correction, and (b) at least one cell in these panels has D ≥0.005 even in control 4. Require both. Report all panels separately, all controls, clipped differences, and frequency of ambiguity in the sign of ΔF. This tests a possible worst-case ceiling conditional on the observed support, without a claim to external replication.

Use bounded linear programming with equality-preserving perturbations and dual absolute-error regression on the corresponding monomials. Derive their relationship and show nesting. Check numerical rank after scaling, agreement with primal/dual certificates, maximum original moment discrepancy and nesting (target <10⁻⁶ in original units). Save a witness for a largest control 4 radius and the associated dual fit. Failure of feasibility checks blocks the corresponding interpretation. Use deterministic row order with no sampling beyond the declared runtime fallback.
