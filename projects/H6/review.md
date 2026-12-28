# H6 independent review

I read only the protocol before deriving and testing these conclusions. Run `python independent.py`. This uses SciPy's piecewise polynomial solver instead of interpolating an inverse approximation or doing bisection. The peak search optimizes in time. I checked one flank per symmetric exact case. This is an independent implementation with a shared interpolation library.

## Derivation and objections

For a flank of unit length followed by native gap length L with secant r, the shared derivative is m=3(L+1)/(2L+1+(L+2)/r). The first derivative at the start of the flank equals one. Hermite interpolation therefore adds (1−m)f to the identity. Direct has L=g+H and r=g/L, so m approaches zero with H increasing at fixed g. Inverse has L=g and r=1+H/g, so m approaches three with H fixed positive and g approaching zero. The suprema follow from max f'=1/3 and reciprocal differentiation. Inside the gap, equal endpoint derivatives m yield derivative m+6(r−m)z(1−z) with z the gap fraction. Direct is at most one and inverse native at least one, as claimed. For exact dates the second flank is the reflection.

The speed as a function of time increases then decreases from the flank origin, with an earlier constant unit-speed segment. Therefore S(t), the width-q average speed ending at t, strictly increases then decreases over [0,1]. Its derivative compares speeds at t and t−q. For windows straddling the speed peak this difference strictly decreases, changing from positive to negative. S(0)=1, S(1)≤1. For q<1, S(q)>1 and S(1−q)>S(1) since S(1) is the unique minimum. Thus S(t)=S(t+q) for a unique t in (0,1−q), with the two endpoints bracketing the peak. Their common value exceeds one. Every grid must hit the closed interval between them and the endpoint-aligned grid attains this lower bound. This also explains why excluding the end t=0 is harmless. For q=1 the phase ending at 1 attains one. The maximum at fixed native width follows by centering on 1/3 while both endpoints are positive, then placing the right endpoint at 2/3 once the left can precede zero. For inversion, using a variable native width d entails the constraint q=d−a Δf. The minimum possible q for fixed d increases strictly since the native derivative is bounded below by 1−a/3>0. Its root gives the greatest feasible d.

## Numerical check

Counts out of 12 positive-H settings on one flank, guaranteed/possible ≥10% in direct and inverted fits respectively.

|q|direct|inverted|
|---|---|---|
|.05|8/8|8/8|
|.125|7/8|8/8|
|.25|6/7|7/8|
|1/3|6/7|6/8|
|.5|3/6|4/7|
|2/3|0/6|0/6|
|.75|0/6|0/5|
|.9|0/5|0/5|
|1|0/3|0/4|

No grid setting guaranteed ≥10% inverted while ruling this out directly. Retain this failure. At q=.75 more settings allow a pulse directly. The larger inverted instantaneous supremum does not ensure dominance after binning.

At H=0, the largest perturbed score was 1.030026 or less across all three methods. At H=4 direct ranged 1.142408–1.219327 and inverted 1.173094–1.286479 (rounded), all 65,536 scores per cubic above threshold. Linear stayed within 0.980392–1.020409 up to rounding at both H. This check fixes bins in true time. Independent signs at the corners give no guarantee throughout the uncertainty box. Deposition varying near a pause and correlated errors deserve separate investigation. Phase fitting on reflected coordinates cannot establish joint attainability.
