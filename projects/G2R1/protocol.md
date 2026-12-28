# G2R1 • When do lost astrometry epochs cost most?

2026-12-28 UTC. Prospective protocol. Algebra and literature only. The broad rank question reduces to standard linear regression, so pursue robustness of a specific repeating design instead.

Consider one measured sky coordinate with independent equal-variance position errors, unknown intercept, proper motion and signed parallax. For Y consecutive years observe at times y and y+h, y=0,...,Y−1, 0<h<1. Two annually repeating factors f1 and f2 have contrast Δ=f2−f1. A visibility season permitting two such dates is assumed. Missing visits are arbitrary. Take the squared norm of the parallax regressor after removing intercept and time as information in units of inverse per-visit error variance. Normalize to Δ=1 for the exact grid.

## Hypotheses

For k<Y missed visits among 2Y, the worst remaining information for an allocation of k deletions leaving counts u,v from the two seasons should be

    Δ² / [ 1/u + 1/v + (h+k/2)²/H ],
    H = [u(u²−1)+v(v²−1)]/12.

Retaining the first u visits of the early season and last v of the late season should attain this. Furthermore the worst allocation is either all k losses in one season or the most even split possible. An ordinary heuristic always deletes in one season. Require examples where it is strictly suboptimal and examples where the most even split is strictly suboptimal. If k=Y all visits in one season can be lost and worst information is zero.

## Registered confirmation

For Y=2..9, h=1/4,1/2,3/4 and k=0..Y, enumerate every surviving set of size 2Y−k. Compute exact residual information directly from times and labels via a centered Gram determinant, without the hypothesized formula. For each fixed surviving pair u,v retain number, minimum and witness. Compare every pair with the formula, also compute the proposed prefix/suffix witness directly. Confirm that the worst allocations suffice and at least one strict failure of each heuristic occurs, including h=1/2. Require correct positive/zero split across k<Y and k=Y. Any counterexample fails that claim. Include full design and single missed epoch. Record maximum absolute errors, allocation counts and heuristic counterexamples. No noisy data or tail estimates.

## Exposure of scheduling tradeoff

For a circular orbit projected onto one coordinate with unit amplitude, center dates on either side of a zero crossing to give |Δ|=2 sin(πh). Choose h from integer days 120..182 divided by 365, also include h=1/2 exactly as an unconstrained reference. For Y=2..12 and k=0,1,Y−1 (deduplicate), maximize the worst information above. Predict at least one strict gain above 1% from changing h relative to half a year at k>0. Report every optimum and relative gain with a sensitivity to small annual orbital eccentricity. Use the same dates on a projected Kepler ellipse, mean anomaly zero at the crossing, scalar factor sqrt(1−e²) sin(E), E−e sin(E)=mean anomaly, e=0.0167. Use double precision with bisection to absolute eccentric anomaly tolerance 1e−13. Treat gains within 1e−10 of a tie as ties, favor smaller h. No re-optimization of orientation. Report both the new optimum and performance at the circular winner. No predictions for real targets. Floating sensitivity is separate from exact tests. No probabilistic sampling, multiple inference, or seed. Keep all failures.
