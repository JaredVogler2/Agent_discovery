# O1 · What a whole track can add to any three observations

## Sharp bound

At ordered times t₀<…<tₙ₋₁, n≥3, constrain scalar positions x(tᵢ) to nonempty bounded closed intervals [lᵢ,uᵢ]. Allow any trajectory with absolutely continuous velocity. Let A be the least essential supremum of |x″|. For i<j<k define

    Qᵢⱼₖ(x) = 2 [(xₖ−xⱼ)/(tₖ−tⱼ) − (xⱼ−xᵢ)/(tⱼ−tᵢ)] / (tₖ−tᵢ).

Let T be the largest, over triples, of the least |Qᵢⱼₖ| in the three boxes. Then

    T ≤ A ≤ 2T.

The factor two is sharp even with unit spacing and equal positive interval widths.

Write Kᵢⱼₖ for the nonnegative linear tent supported on [tᵢ,tₖ], zero at the endpoints and of height 2/(tₖ−tᵢ) at tⱼ. Integration by parts gives Qᵢⱼₖ(x)=∫Kᵢⱼₖ x″. Every tent has integral one. Thus T≤A and each three-position bound is attained by a quadratic through positions attaining its minimum.

## The dual

Let H be the matrix of adjacent Q rows and let B map acceleration a to its integrals against the adjacent tents. Then Hx=Ba is necessary and sufficient for position vector x and bounded a to be compatible. Integrate a twice and add an affine function since the kernel of H consists exactly of sampled affine functions. The position box X is compact. The set K=B{a: ‖a‖∞≤1} is compact, convex and centrally symmetric by weak-star compactness of the bounded ball and integration against integrable functions. K contains zero in its interior since the tents are independent. A is the least dilation at which HX meets AK. These optima exist.

For any vector λ on interior observations let f be its linear combination of adjacent tents and μ=Hᵀλ. Its distributional second derivative, extending f by zero, has atomic weights μ at the sample times. The support function of K in direction λ is ∫|f|. Consequently

    A = max(0, max_{λ ≠ 0} min_{x∈X} μ·x / ∫|f| ).

Every ratio is a lower bound. When A>0 a supporting hyperplane separating HX and the interior of AK gives equality. The numerator uses lᵢ at positive μᵢ and uᵢ at negative μᵢ. For maximizing λ and optimal trajectory x the inequalities

    min_{z∈X} μ·z ≤ μ·x = ∫f x″ ≤ A∫|f|

are equalities. Thus positions are at the specified endpoints wherever μᵢ≠0. Acceleration equals A sign(f) almost everywhere where f is nonzero.

## A forced triple at the dual peak

Assume A>0. Choose an absolute peak of f, say f(tⱼ)=M>0. If needed negate positions and their boxes together with the multiplier. At a plateau choose an endpoint having a strict downward slope jump. This peak is interior and μⱼ<0. A positive slope jump must exist on each side since f starts and ends flat at zero and must rise and fall. Choose the nearest positive jumps μᵢ and μₖ on either side. Then f is concave on [tᵢ,tₖ].

Both endpoint values are at least −M. Thus f is positive on the interior half of each side nearest the peak, up to endpoints. The tent Kᵢⱼₖ puts exactly 3/4 of its mass on those two halves together. Even with acceleration −A elsewhere this gives Qᵢⱼₖ(x)≥A/2. But xᵢ and xₖ are at their lower endpoints and xⱼ is at its upper endpoint. This triple already attains its minimum over the boxes. Hence T≥A/2.

## Sharpness and the discrete control

On unit spacing adjacent Q rows are second differences. Let J use only adjacent triples. E minimizes the maximum absolute second difference over simultaneous position choices. Each long tent is the nonnegative combination of unit hats with coefficients given by its values at interior nodes. These coefficients sum to one by integration. Each long Q is therefore a convex combination of adjacent second differences. Hence

    J ≤ T ≤ E ≤ A ≤ 2T.

The discrete dual replaces ∫|f| with Σ|λᵢ| by using the unit cube in place of K.

Use n unit-spaced centers (−1)ⁱ with radius ρ∈[0,1). Adjacent triples force T≥4(1−ρ), and the choices (1−ρ)(−1)ⁱ attain that bound simultaneously in E. Choose unit multipliers of alternating sign opposite the centers at every interior node. Each adjacent difference contributes at least 4(1−ρ) with its chosen sign. The integral of the absolute linear interpolant of the multipliers with zero endpoints is (n−1)/2. Therefore

    2(n−2)/(n−1) ≤ A/T ≤ 2.

As n grows this proves sharpness. When ρ=1 the zero track is feasible.

## Certified numerics

Restrict acceleration to be constant on m equal subintervals of each unit interval, giving optimum Aₘ. The dual denominator becomes Σ|∫cell f|. On a unit interval with endpoint multipliers p and q, the integral of |f| equals (|p|+|q|)/2, less |pq|/(|p|+|q|) when their signs differ. In that case it is at least (|p|+|q|)/4. Cancellation is possible in at most one subinterval. The lost absolute integral is twice the smaller triangle area there, at most (|p|+|q|)/(4m²) by the slope. Comparison of the two support functions gives

    (1−1/m²)Aₘ ≤ A ≤ Aₘ     for m≥2.

[solver.py](solver.py) uses numerical optimization to propose actual certificates. A rational λ gives a lower bound through the exact absolute integral above. Piecewise constant acceleration matching a single set of allowed positions gives an upper bound. The lower bound can include T and the discrete dual. At a deleted fix with unrestricted position the corresponding μ coefficient must be zero. The three-point bound omits that fix and retains actual elapsed times.

For even m and rounded proposals let eᵢ be target second difference minus achieved hat integral, adjoining zero errors at the endpoints. Add (3eᵢ−eᵢ₊₁)/2 to the first half of cell [i,i+1] and (3eᵢ₊₁−eᵢ)/2 to the second. The declining left hat has half-interval integrals 3/8 and 1/8, so this contributes eᵢ/2. The rising right hat receives eᵢ₊₁/2. Each interior residual is exactly repaired. The upper bound uses the resulting peak including any increase from repair.
