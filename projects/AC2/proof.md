# Margin and short certificates

Let η = 1/4. For each b = 0,1 let Aᵦ, dᵦ and qᵦ be its gain, symmetric half-width and shear weight. Use Pᵦ = Aᵦ dᵦ. Put X = P₁−P₀ and h = q₀−q₁. All angles below are numerical values in degrees.

For fixed observed D = U−L, a proposed reading L is feasible exactly when

    |L + qᵦ D − s(Pᵦ + Aᵦ o) + Aᵦ b| ≤ ε

for some allowed overshoot o. Necessity follows from convex averaging of endpoint errors. Conversely take V = D and set both errors to the displayed signed discrepancy. Different events can use different overshoots and errors. A preceding state u−2sη lies strictly inside the band. Thus each interval witness has a trigger realization after a reset.

For each sign and contrast define C = X − η(A₀−A₁)/2 and W = 2ε + η(A₀+A₁)/2. The two intervals for L overlap exactly when

    |s C + h D − A₁| ≤ W.                                        (1)

Indeed their centers are s(Pᵦ + η Aᵦ/2) − Aᵦ b − qᵦ D and their radii are ε + η Aᵦ/2. All only-parameter constraints are linear in Aᵦ, Pᵦ, h. In particular 3Aᵦ ≤ Pᵦ ≤ 5Aᵦ and |h| ≤ 1/2. Every h can be realized by q₀ = (1+h)/2 and q₁ = (1−h)/2. Feasibility for the entire set requires one such choice across events.

## The largest ambiguity threshold

Define I₊ and I₋ as the smallest closed intervals containing the contrasts at positive and negative triggers respectively. Call a schedule balanced if both are present and I₊ intersects −I₋. For any finite nonempty schedule the minimum error admitting overlap is at most 11/40. It equals 11/40 **if and only if the schedule is balanced**.

* Upper bound. Set A₀ = 6/5, A₁ = 4/5, P₀ = 18/5 and P₁ = 73/20, so X = 1/20 and C = 0. Set h = 0. At ε = 11/40, W = 4/5. This meets every (1). P₀ is initially at its lower bound but P₁ has room in both directions.
* Balanced lower bound. For some D in I₊, −D belongs to I₋. By convexity the two corresponding inequalities (1) hold. Averaging gives A₁ ≤ W. Hence ε ≥ (7A₁−A₀)/16 ≥ 11/40.
* Necessity. If only one sign occurs, A₀ = A₁ = 1, d₀ = 4, d₁ = 4+s, h = 0, o = 0 suffice even at zero error. Otherwise disjointness means either min I₊ + min I₋ > 0 or max I₊ + max I₋ < 0. Choose respectively h small positive or small negative. Write a and b for the minima of hD within the positive and negative groups. Then a+b > 0. In the upper-bound witness move P₁ slightly to make C = (b−a)/2. All sC+hD are now at least (a+b)/2 > 0 and below A₁ for small enough |h|. Decreasing ε by (a+b)/4 preserves feasibility.

## Three events suffice even below the maximum

Fix any ε. Divide (1) by A₁ and write x = C/A₁, y = h/A₁, w = W/A₁. The admissible triples form a convex set K. In fact the underlying unscaled triples (C,h,W) and positive denominator A₁ are affine on a convex parameter set. A convex combination of normalized triples can be realized by mixing the underlying parameter choices with weights proportional to the desired weights divided by their denominators.

Each event contributes the convex set |sx + Dy − 1| ≤ w. These event sets all contain (0,0,1). If the full system is infeasible, the finite-dimensional Helly theorem in three dimensions gives at most four sets with empty intersection. One must be K. At most three events therefore suffice for infeasibility at that ε. For a positive optimal margin take ε approaching it from below. A single subset occurs infinitely often because the schedule is finite. Its own margin is at least the limit, and at most that of the entire schedule by monotonicity. For zero margin any single event suffices.

The bound is sharp. The positive events at −4 and +4 with one negative at 0 are balanced, yet no pair is balanced. For computation, for either sign all events between its two extreme D values are redundant by convexity of (1). Applying the argument to the extreme events alone gives a certificate using at most three of at most four extremes. The result concerns **conditional worst-case separation**. The feasible parameters for a specific observed series of lower angles could still depend on all events.
