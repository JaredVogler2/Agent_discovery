# AA4 • Matched extension of mixed-width weaves

2026-12-28 UTC. No enumeration or numerical checks yet. [Classical geometric shear](https://doi.org/10.1016/S0266-3538%2896%2900136-4), [TexGen](https://texgen.sourceforge.io/) and [reduced mechanics](https://arxiv.org/abs/2606.23658) already treat architecture and contact. Target a conditional inverse example with an exact matched *pair of functions*. A geometric travel limit may differ from laboratory shear stiffening, buckling or frictional locking.

## Hypotheses

Use a periodic woven grid, pitch one in both families. Each ribbon has a rectangular footprint strip, thickness t measured vertically, cross-section level across its width, and center height a continuous function of its along-strip coordinate bounded by ±t/2 with slope ≤S. At a crossing the binary weave selects which ribbon is above. No interpenetration, contact allowed and no friction. Centers are pinned in projection and there is no imposed axial strain limit. Shear γ changes the right angle to π/2−γ with fixed distances between successive crossing centers on each ribbon. Geometric lock is the supremum feasible γ in [0,π/2).

For every adjacent same-family gap let q be the mean width of the two ribbons. Predict a necessary and sufficient same-family requirement cos γ≥q. For each opposite-family ribbon of width w crossing that gap with a change of over/under sign, predict additionally

    (1−t/S) cos γ ≥ q + w sin γ.

Derive by contact projection, slope and a constructive height field. Equal-width control should have the same limit for all interlaced patterns. Do not assume extension curves alone determine t, S or the force law.

For extension along each family at zero shear, lengthen pitch along it to 1+e without transverse contraction. Contact plateaus stay fixed in length, free spans bridge by straight ramps. For a link between consecutive crossings use projected free span 1−q+e and height change t if signs switch or 0 otherwise. Energy per link is its own ribbon width times any common function of q, switch and strain, optionally different by family. This includes the test energy w(L(e)−L(0))²/(2L(0)) with L the ramp length. Prestress, edge bending and coupling of spans are excluded. Match weighted switching totals in each family by q class, so both whole curves should agree. Contrast with retaining individual width classes, which should preclude a shear difference.

## Fixed search and controls

Enumerate every binary 6×6 matrix with three ones per row and column. Labels matter. Broad ribbons are twice as wide as narrow. Use two broad ribbons per family at zero-based indices {0,k}, k=1,2,3 independently in warp and weft. Keep layouts fixed within a comparison. At narrow width .25, t=.04 and S=.5, group by the six weighted totals of switches (sum of own widths in narrow units, separately for narrower pair, mixed pair and broader pair, then for the other family). Within each group compute the difference between largest and smallest geometric limits. Report counts and select the greatest contrast with ties within 1e−9 degrees resolved by lexicographically smallest (warp k,weft k,signature), then smallest row-major bit strings at each end. The question is existential. No prevalence inference from combinatorial frequencies.

Predict a difference ≥5° and a difference ≥3° retaining direction for that fixed pair at all 27 combinations of narrow width .23,.25,.27, thickness .03,.04,.05 and slope cap .4,.5,.6. Verify both analytic derivative forces under the displayed energy directly on e=0,.001,…,.1 for each family and combination (absolute discrepancy ≤1e−10). Test a broad-to-narrow ratio of 1.9 and 2.1 at the nominal parameters and report relative force changes excluding zero and shear contrast. These perturbations can break exact matching. Seek an analytic bound. Check the winning contact threshold independently by feasibility with explicit piecewise-linear height constraints near the limit. Any discrepancy or missed target defeats the corresponding claim. If no nonzero difference appears, preserve the negative result.

## Bias-extension comparison

No matched physical cells identified. As a descriptive check only, [Barbagallo et al.](https://arxiv.org/abs/1604.04298), fig. 11, report specimen I after 56 mm travel. The photo was viewed during scouting. No quantitative extraction yet. On page 14 rendered at 110 dpi with pdftoppm, use grayscale <50 and y=463…650, inclusive zero-based pixels. Compute vertical span from first through last dark pixel per column, median center x=453…481 divided by median pooled end spans x=218…222 and 714…718. Repeat at cutoffs 35,70. Compare with the ideal symmetric trellis transverse ratio sqrt(1−sin γ) at the two synthetic limits. No claim that this unbalanced interlock locks at 56 mm, has the synthetic geometry or obeys the symmetric motion. Report the mismatch and asymmetric deformation. This check cannot validate a lock angle.
