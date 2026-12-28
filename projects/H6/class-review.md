# Lead check of the corrected bound

This analytical check follows disclosure of the 36 original failures and the proposed correction. Orient each flank from its outer end toward the gap and write u,w for its two slopes minus one. With age coordinate t on [0,1], depth up to an additive constant is

    t + u t(1−t)² − w t²(1−t).

At the middle of the gap the derivative is 3p/2 minus one quarter of the sum of the gap-end slopes. Thus at least one flank has w≤3p−1. Fix that flank.

For a bin of width q centered at z, the coefficients of u,w in its average rate are 3z²−4z+1+q²/4 and 3z²−2z+q²/4. These hold by continuity for q=0. The first vanishes at c from the [plan](class-plan.md), inside [q/2,1−q/2] since the first coefficient at the two ends is (1−q)² and −q(1−q). The second equals 2c−1≤0 there. This proves the claimed lower bound when p≤1/3. The proposed negative deviations make the rate concave in z with its maximum at c. At q=1 the full-bin rate is one.

For p≥1/3 the mean of the two end-bin rates is 1+(1−q)(1−2q)(u+w)/2. The central rate is 1−(1−q²)(u+w)/4. For q≤1/2 at least one is at least one. For q>1/2 the larger end-bin rate is

    1 + (1−q)[(1−2q) min(u,w) + (1−q)|u−w|].

Since min(u,w)≤3p−1 this gives the corrected bound. Equal deviations u=w=3p−1 make the rate convex in z, with equal maxima at the two ends. This also explains how every long bin can average below one despite a unit mean over the entire interval.

For the low-p branch the two flank slopes lie in [0,1]. For high p and short bins use unit slopes, and for long bins use 3p at both flank ends. Keep other slopes one. On ordinary intervals all scaled slopes lie in [0,3] and on the gap the slopes divided by p lie in [0,3]. This box suffices for monotonicity. At its four corners the normalized derivative is respectively 6t(1−t), 3(1−t)², 3t² or 3(2t−1)². Affinity in the slopes gives the full box. This confirms global attainability under the specified freely chosen knot slopes. It does not require a particular software interpolation rule.
