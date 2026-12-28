# AG1 follow-up • Two faces exposed to the same spectrum

After the single-face results, including failure of the paired-median prediction. Same frozen primary spectra and weights only. No joint differences optimized yet. This extension cannot confirm the failed primary.

## Relative ordering

Take all six pairs of different primary normals in increasing order per kept snapshot. For face N let F_N be the integrated positive projected fraction. For each pair (N,J) compute the continuous sharp interval of F_N−F_J, requiring both faces use the same probability law within each bin. Compare with [lo_N−hi_J, hi_N−lo_J] where the two marginal envelopes are treated as independently attainable. Predict at least one case where this latter interval contains zero but the joint interval excludes zero by at least .001. Otherwise this prediction fails. Also predict the median ratio of joint width to independent width is below .90 across the full panel. Report both decisions separately. Include counts of order reversibility (both signs feasible) and the maximum-entropy difference on each pair.

Partition the circle at the four sign changes of the two projected cosines. On each arc the objective is linear in the first moments. Assign an unnormalized mass, first and second moment per arc and enforce that these sum to the reported moments. Predict that a positive semidefinite arc moment matrix M and M(−cos γ,cos ψ,sin ψ)ᵀ in the Lorentz cone suffice for that arc of center ψ and half-width γ. Prove by removing a boundary atom then constructing a chord measure. Compute by conic optimization, check residuals against reconstructed atomic solutions and dual bounds with target 10⁻⁶. Verify by independent angular LP at least all overlapping cases within 10⁻⁴ in normalized power.

## Algebraic controls

Separately, using the 1,008 nominal single-face band calculations, test the following proposed exact shortcuts. Denote E(X,Y)=(x,y), E(X²,XY)=(a,b) and r=√(a²+b²), M positive definite. Predict

- The lower endpoint equals (x+max(|x|,r))/2 if and only if |x|≥r or |y−xb/a|≤1−r²/a.
- The upper endpoint equals (x+√a)/2 if and only if |√a y ± b|≤√(1−a)(√a ± x) for both signs.
- Width never exceeds 1/8, attainable in the mathematical model.

Prove or refute the conditions, report counts and gaps and flag any predicted equality residual over 10⁻⁶ or predicted strictness whose gap is ≤10⁻⁶. Small positive gaps under tolerance alone are not mathematical contradictions.
