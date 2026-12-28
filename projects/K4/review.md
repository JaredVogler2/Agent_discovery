# Independent checks on the host signature

The lead used the supplied response templates and aperture geometry before receiving the primary results. In [independent.py](independent.py) an orthonormal basis of the three pixel moment rows gives white summary noise. The normalized cross product of the two pointing columns then gives one nuisance-free direction per quarter. Dotting each host response into that direction reduces the test to fitting one vector of four numbers with a scalar multiple of the other. For pixel data, a two-column normal-equation solve removes the pointing contribution, followed by the same scalar fit.

The [output](independent.txt) agrees on the small-distance powers and all 72 directions per template set and brightness split in the primary quarter-pixel comparison. The calibrated pixel to summary median ratios range from 3.197 to 9.946. These checks share interpolated templates. They do not independently verify the pixel response calibration.

To check the cancellation, subtract d times the directional pointing column from the template difference. With h evaluated at the midpoint this leaves (1/2−f)d² h″ − d³ h‴/12 + O(d⁴), for a four-times continuously differentiable response. Subsequent projection can only reduce the norm. A nonzero leading derivative before projection does not guarantee a nonzero residual afterwards. With three summaries, one quarter, and a full rank rival design, every signal can be fitted. Four quarters help only to the extent that their projected host ratios differ. The Gaussian small-distance result need not apply across a spline knot in an empirical calibration.

## Exact joint threshold in the linearized three-summary model

Post-result extension by the lead. In each quarter solve the invertible three-equation system

    h₊,q = r_q h₋,q + D_q w_q

with real ratio r_q>0 and two-vector w_q. Let the nominal plus amplitude have modulus A>0, the nominal minus modulus Ac, and both allow relative error e<1. Denote actual amplitudes by a_q and b_q. Identical observations force b_q=r_q a_q and j₋,q−j₊,q=a_q w_q by uniqueness. Thus necessarily

    c_min = max(r_q) (1−e)/(1+e) ≤ c ≤ min(r_q) (1+e)/(1−e),
    |a_q|/A ≥ (1−e) max(1,c/r_q).

If the first interval is empty there is no overlap at any pointing budget. Otherwise the exact smallest common bound on the norm of either hypothesis's shift in every quarter is

    J* = A (1−e)/2 max_q [ ‖w_q‖₂ max(1,c_min/r_q) ].

Necessity follows from the triangle inequality and monotonicity in c. For sufficiency choose c=c_min, both nominal amplitudes real positive and all actual plus amplitudes equal to their individual lower bounds. The nonempty interval ensures both upper bounds hold. Set the minus amplitudes to r_q times the corresponding plus amplitudes and split each differential shift equally and oppositely. Complex phases cannot lower this threshold. This also recovers the proposed unrestricted-shift coherence threshold by solving the interval condition for e.

The [direct solution](overlap.py) gives [numerical thresholds](overlap.txt) at separation 0.25 pixel, A=0.001 and e=0.01. Across all 288 unsmoothed cases J* ranged from 0.000124019 to 0.000155475 pixel. Every case admits overlap at 0.0003 and every case excludes overlap at 0.0001, even allowing alternatives to the particular registered witness. The smoothed cases share both conclusions. These are conditional calculations for fixed templates. They assume no restrictions on the relative directions of the two possible pointing shifts and concern the linearized fundamental alone.
