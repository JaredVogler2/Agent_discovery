# A threshold projection for integer rate bounds

Consider a finite line of six-minute ticks, observed heights xⱼ on a nonempty subset, and unobserved integer heights in mm. Every adjacent height change must have absolute value at most R, a positive integer. Use the binary label one for a height at least the integer T.

## Exact reduction to independent binary choices

A completion exists exactly when |xᵢ−xⱼ| ≤ R(j−i) for every successive pair of observed ticks i < j. Necessity follows by summation. Successive checks imply the same inequalities for every observed pair. Define the lower and upper envelopes

    Lᵢ = max over observed j of xⱼ − R|i−j|
    Uᵢ = min over observed j of xⱼ + R|i−j|.

These standard [Lipschitz extensions](https://doi.org/10.1090/S0002-9904-1934-05978-0) agree with every observed height, satisfy L ≤ U and are R-Lipschitz since maximum and minimum preserve that property. Thus they are feasible completions and enclose all others. At a missing tick only the nearest observed neighbor on each available side is needed. The observed-pair inequalities make any more distant cone on the same side redundant.

Now pick *any* binary string between the thresholded envelopes coordinate by coordinate. Map each zero to T−1 and each one to T. Adjacent differences are at most one, so this artificial height string also satisfies the step bound. Clamp it pointwise to [Lᵢ,Uᵢ] by a maximum then a minimum. This restores every observation and preserves the bound. A chosen zero remains below threshold since Lᵢ < T. A chosen one stays at or above threshold since Uᵢ ≥ T. Therefore **every combination** of individually optional labels is jointly realizable.

This proof uses one threshold at a time and no acceleration or common-storm constraint. Reported sensitivities are separate models. It would be incorrect to assert arbitrary combinations across multiple thresholds on the same completion.

## Computation

At missing tick i, a positive is possible exactly when R reaches the maximum of zero and the ceilings of (T−xⱼ)/|i−j| for available bracketing observations. For a negative substitute (xⱼ−T+1)/|i−j|. This is valid after verifying compatibility of the entire height series. Sorting the two lists of critical rates by phase makes repeated cap queries simple counts. With unlimited rates every missing label is free.

Within each hourly phase the possible signed counts at station A minus those at B now form a full integer interval [lⱼ,uⱼ]. Independent choices across phases and stations are possible by the projection proof. Let L and U be the sums of lower and upper endpoints, in six-minute ticks of difference. Apply [J2's interval test](../J2/gaps.md). A positive hourly difference at j opposing a negative full difference is possible exactly if

    uⱼ ≥ 1 and max(1,lⱼ) + L − lⱼ < 0.

This chooses the smallest attainable positive at that phase and all other phases as small as possible. The opposite orientation needs lⱼ ≤ −1 and min(−1,uⱼ) + U − uⱼ > 0. Every completion reverses the ranking precisely when lⱼ > 0 and U < 0, or uⱼ < 0 and L > 0. Indeed a change in hourly orientation would require a reachable zero. Allowing both rates to grow only enlarges the feasible set. A forced comparison lost with unrestricted gaps therefore has a first integer cap increment destroying necessity, located by binary search.
