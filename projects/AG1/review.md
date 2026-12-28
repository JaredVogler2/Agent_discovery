# Independent directional optimization

I worked from [the extracted bands](panel.csv) before seeing the conic solver results. The [independent solver](independent.py) checks direction, flags and positive definiteness and fits nonnegative masses at discrete bearings directly in the original reference frame. The five equalities impose total mass and reported harmonics. A minimization on a subset of directions gives an upper estimate of the continuous minimum. For the maximum I minimize the negative objective.

The dual polynomial y·(1, cos θ, sin θ, cos 2θ, sin 2θ) should lie below the chosen objective everywhere. I check its excess on 32,768 equispaced nodes and add directions of local violations to the restricted optimization. Between consecutive nodes of spacing d, the excess is at most the larger endpoint excess plus

    d² (1 + norm(y₁,y₂) + 4 norm(y₃,y₄))/8.

This follows by bounding the second derivative on each interval. Every positive-part kink for the four selected orientations lies on a node. Deduct the maximum excess and interpolation allowance from the dual constant term. The result gives an external estimate of the minimum. The [band table](independent.csv) and [aggregate checks](independent.txt) are numerical, subject to floating point, LP feasibility and output rounding. The second-derivative argument controls angular discretization alone.

I expanded the planned check of two faces at the first snapshot to all four faces and 12 snapshots. Taking medians of the inner and outer widths puts the 180° median between .05273 and .05274. Taking each inner south width minus the corresponding outer west width and conversely puts the paired median difference between .01681 and .01683. Thus the conjunctive prediction fails even allowing for the angular approximation. The gap between the individual medians is larger than .02, which explains why replacing paired differences with a difference of medians could reverse that verdict. Weights refer only to selected bins. No seasonal or structure-specific interpretation follows.

Supplemental Crossref metadata check, 28 December 2026, “wave directional moments flux upper lower bounds directional spectrum reconstruction wave energy buoy first second Fourier coefficients”, found [directional spectrum reconstruction](https://doi.org/10.1016/j.oceaneng.2026.126729). A metadata comparison cannot establish priority for the flux bounds.

## Same-spectrum comparison

Following the second registration I repeated the LP for each difference of two face objectives. The combined function has kinks at nodes and its curvature between nodes is at most two, so the same interpolation argument applies with 2 replacing 1. [All 72 checks](joint_grid.txt) include both inner and outer endpoint estimates. The common-law restriction narrows intervals but does not resolve an ordering in any of the three overlapping comparisons in this panel.

After the original joint solver flagged one gap above tolerance, I rechecked snapshot 426960, faces 180° and 225°, band 21 on a 131,072-node verification grid. [Higher-resolution output](audit.txt) places the upper endpoint between −.3648866044 and −.3648865822 before allowing for solver feasibility and rounding. The original conic value of −.3648866596 lies about 5.5×10⁻⁸ below this numerical bracket. A separate rotation of the conic coordinates put it inside the bracket. This discrepancy is tiny compared with the registered integrated tolerance. The original gap remains part of the record.

For the universal width bound, E|X| lies between E[X²] and √E[X²]. Half the difference peaks at E[X²]=1/4. With zero means and zero mixed moment, put mass 1/8 at each horizontal pole and 3/8 at each vertical pole for the low endpoint. For the high endpoint use four equally weighted points at (±1/2, ±√3/2), with independent signs. They have the same moments and give incoming fractions 1/8 and 1/4. Thus the limiting width can occur with full two-harmonic measurements.

## Moment reduction audit

The arc certificate uses the trace identity H₀₀=H₁₁+H₂₂ as well as the cone condition. In rank two, the line through the normalized mean in the covariance direction gives two distinct circle points. A nonnegative Lorentz norm squared of the localized moment vector forces the two weights after localization to have the same sign or one zero. Nonnegative time component then forces each nonnegative. For full rank, subtracting the maximal feasible atom at an endpoint leaves the localized vector unchanged because the localizing function vanishes there.

In the single-face reduction, h and the existing X column give the two signed first-moment vectors directly. Their minimal rank-one contributions use their X entries as denominators, both strictly positive unless the ellipsoid inequality saturates in the X direction. The residual Schur complement has zero X column. Its trace mismatch is exactly the negative of the sum of the two cone-induced nonnegative mismatches, so proportional splitting enforces both trace identities. At equality in the X direction, Cauchy–Schwarz forces h to equal the X column up to sign. The surviving cone condition then permits one semicircle for all mass. This explains why just three unknowns suffice in this model.

The dual angular method builds on established moment techniques. A repeat search by the analyst found prior work using angular LP for sector shares. The specialization to projected power has a different objective. External priority review is still needed.
