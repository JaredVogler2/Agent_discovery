# Certificate derivation

## Finite disks

Use lengths in metres. Put R=12, L the slope limit and a the aperture radius. For a uniformly sampled point on a disk centered distance d>a from the head let D be its distance from the head. Each test disk is inside the spray cutoff. Then D∈[d−a,d+a] and

    d ≤ E D ≤ sqrt(d²+a²/2) ≤ d+β,    β=a²/(4d).

These follow by convexity of the norm, the second moment of a uniform disk and the tangent bound for the square root. A reading within ε of the nominal disk average implies for any r

    f(r) ≥ 1 − (d+β)/R − ε − L [max(|r−d|,a)+β].

Indeed Lipschitz continuity costs L E|r−D|. Interpolate that convex distance function between the two endpoint values. Equal weights give max(|r−d|,a), and using the actual mean changes that average by at most β. For a nonincreasing profile the cost involves only E(r−D)₊, so replace max by the mean of the positive parts at the two endpoints. For a=0 use the point limit. Take the maximum with zero and over all centers. The resulting lower envelope is L-Lipschitz and extends by zero at R. Use the stated positive-part formula only in the monotone case.

For the equal-area control, center distances are rounded down by less than 0.0001. β decreases with d. We therefore deduct another (1/R+L) times one radial tick for the possible change of the other terms. The resulting envelope may be loose. It need not itself satisfy the measurements or volume constraint.

## Area and arithmetic

The volume per head is 2π∫rf(r)dr=48π. Summing over the lattice and integrating one period gives mean π/3 by tiling. For a field H and area measure normalized to unit mass let

    q(H)=4 inf { ∫_A H : area(A)=1/4 }.

This functional is monotone and 1-Lipschitz in maximum absolute depth error by integrating a uniform error over each A. DU=q(H)/(π/3). For equal-area pixels, q of a piecewise constant field is precisely the mean of the smallest quarter of pixel values. Ties are harmless. At most four lattice corners contribute within a period. Consequently a radial envelope or witness with Lipschitz constant L changes by at most 4L times the pixel half-diagonal. Symmetry allows exact reduction to the quarter square. There is no assumption on which quarter is driest.

The [integer implementation](geometry.py) uses Q=10,000 radius ticks/m and H=100,000,000 depth ticks/unit. Grid midpoint coordinate magnitudes are 6(2i+1)/n. The estimated radial floor is verified between adjacent squares using int64. At n≤4096 both squared distances and checked squares are below 5×10¹⁷. Radial clipping at 12 is exact for the zero extension. For each envelope line the intercept rounds down once and slopes on tick distances are exact. For witnesses the endpoints round down once before integer interpolation and flooring. Height errors are bounded by 2/H per contribution. With H denoting the tick count, a sufficient depth guard is

    4 [ L (6 × 1.41422/n + 1/Q) + 2/H ].

Use L=1/12 for the nominal cone. Integer sums fit signed 64 bits by the bounded heights (<4 per head) and at most 4096² retained samples. Rational bounds 3.14159265 < π < 3.14159266 and outward rounding to six decimals give [bounds.csv](bounds.csv). Only the lower endpoints for envelopes are certificates on the unknown field.

## Counterexamples at replicated radii

[search.py](search.py) uses piecewise linear splines at 0.1 m intervals. Constrain the three knots at d−0.1,d,d+0.1 to nominal. A spline then agrees with the nominal cone throughout every aperture, including the full transverse extent of the disk. The exact integral ∫rf(r)dr equals the dot product of heights with weights (1,6,12,…,714,359) divided by 600. Require this dot product to equal 14,400, adjacent differences at most 0.018 in magnitude, nonnegative values and the last knot zero. The optional monotone condition further prohibits increases.

For a fixed low-quarter mask, mean field depth on that mask is linear. The search alternates masks and LP fits. It selects a candidate on a coarse grid, rounds its free coordinates, mixes one part per million of the nominal shape to add slack and restores volume by correcting one free knot. Exact fraction tests on the final candidate and the separate continuous-area enclosure justify existence regardless of heuristic convergence.

## First harmonic

Write F=f(r)+b h(r) cos(θ−φ) with b≥0 and h as in the [plan](angle-plan.md). Rotation and reflection of a disk imply that the three readings at d=3 before error are a common radial mean plus b C cos(θ_j−φ). Here C is the disk average of h(D) times the cosine of angular offset from its center ray. Every sampled D is within 1.1 m of a maximum, so h(D)≥0.45. Offset cosine is at least sqrt(1−(0.1/3)²)>0.999. Thus C≥0.45×0.999.

The three cosine values span at least 3/2. After rotation, reflection and possible sign reversal the phase offset lies in [0,π/6], where the span is (3/2)cos φ+(√3/2)sin φ≥3/2. If each reading is within ε of its nominal prediction,

    b ≤ B=4ε/(3×0.45×0.999).

Apply the radial certificate to the ten distinct radii with tolerance ε+B. Each field contribution has harmonic amplitude at most B. Each component of the sum of four weighted unit vectors from corners toward a point is bounded by 2 because there are two corners on either side. The resulting depth penalty is ≤2√2 B. For the post hoc refinement, in any projection at most three corners can have strictly positive projection since the point is in the convex hull. Any three include a pair of opposite corners. Those two unit vectors have nonpositive dot product (the rectangle is contained in the disk on its diagonal), so their weighted sum has norm ≤√2. Thus (1+√2)B suffices. Zero-radius terms vanish. The penalty on DU is this depth penalty divided by π/3. If the peak may be at 5 m the pointwise lower bound on h across the anchor vanishes. We report only nonnegativity there.

## Any one-ray orientation

Choose f(r)=(1−r/12)₊, b=0.66 and h(r)=(1−|r−3|/3)₊. Piecewise linearity and checking 0,3,6,12 verify f≥b h. The transverse cosine is a sine relative to the ray, odd across the entire line. All disks centered anywhere on the line therefore measure the same averages as the nominal cone. The volume is unchanged. The perturbation is supported in radius 6 so its translated copies do not overlap except on null boundaries.

Take a sector of radius 6 and opening 2 radians centered on maximum negative perturbation, wrapping across cell edges. Its area is 36, exactly a quarter, and its mean perturbation is −0.33 sin(1) since the radial area-weighted mean of h is 1/2. The following bound on the nominal field throughout radius 6 makes the argument independent of orientation.

Let z=r/12≤1/2, c=cos θ and s=sin θ with 0≤θ≤π/4 after symmetry. Axis-neighbor contributions are the positive parts of g(c),g(s) with g(t)=1−sqrt(1+z²−2zt). When g(s)≤0, the diagonal contributes zero (s≤z/2 for z>0) and total is ≤1. When both neighbors contribute, g(c)+g(s) increases with θ because the derivative sign reduces to

    (c+s)(1+z²) ≥ 2z(1+cs).

In fact (1+cs)/(c+s)≤3/(2√2), whereas (1+z²)/(2z)≥5/4. The diagonal contribution also increases. At θ=π/4 the total becomes

    3−z−2 sqrt(1+z²−√2 z) + (1+z−√2)₊.

Before the last term activates, differentiation bounds this by 3−(√2+√6)/2. Afterwards it increases to 4−√2−2 sqrt(5/4−√2/2). Using rational root bounds and the four-term alternating Taylor lower bound for sin(1), [angle.py](angle.py) gives DU≤0.796895 for every ray.

For the horizontal ray the additional grid check uses the nearest lattice site and the exact sign pair under vertical reflection. The lobe is 0.22 y times min(1,(6/r−1)₊), with signed local y. At radius zero use the continuous extension. Radial tick rounding with y held fixed costs ≤0.88/Q because |y|≤6 and the varying part begins at 3 m. The full lobe is 0.22-Lipschitz by bounding its radial and angular derivatives together (the two components are bounded by 0.22 times the absolute sine and cosine). Along any segment through the periodic cell at most one lobe is active at a time. Adding the nominal 1/3 field bound gives the spatial guard in the code. The integer numerator before division is ≤132 H n (3Q), within signed 64 bits.
