# AF1 · Recovery formulas

## Two symmetric classes

Let u be the scaled local perturbation of 1−cos θ around the prescribed nominal field. Up to sign and surface tension, the change in horizontal force is F = ∮u dy on a counterclockwise perimeter. At points sᵢ in arclength coordinates, measurements have additive errors at most e in magnitude, with every such error vector allowed. For either symmetric convex class in the [plan](protocol.md) the minimax radius is the supremum of F over fields satisfying |u(sᵢ)| ≤ e. Indeed ±u can give identical zero readings. Conversely half the difference of any two fields producing the same data is admissible at zero, so the midpoint of their feasible force interval (using the entire feasible set) achieves that radius when finite.

## Arc optimization

Under |u′| ≤ 1 write the arc from reading i to i+1 as Iᵢ. By integration by parts and adding constants cᵢ, obtain

    F = Σᵢ ∫ over Iᵢ (cᵢ−y)u′ ds + Σᵢ (cᵢ−cᵢ₋₁)u(sᵢ).
    R = min over c of Σᵢ ∫ over Iᵢ |y−cᵢ| ds + e Σᵢ |cᵢ−cᵢ₋₁|.

The second expression first bounds F above. For equality take a minimizer (coercive continuous objective), and use its convex optimality conditions. The subgradient of each integral in cᵢ is the integral of a selection of sign(cᵢ−y), allowing [−1,1] on ties. Select these functions as u′. The subgradients of the jump penalties give node values u(sᵢ) in e sign(cᵢ−cᵢ₋₁). Stationarity in cᵢ is exactly that the integral of the assigned derivative is u(sᵢ₊₁)−u(sᵢ), hence the choices produce a periodic field attaining every term. The constants also specify an estimator by weighting readings with cᵢ−cᵢ₋₁.

At e=0 each cᵢ is an arclength median of y. For two or three arcs the cyclic penalty reduces to twice e times the range of constants. For trial minimum a and maximum b one clips the individual medians to [a,b]. If Gᵢ(x) is the derivative of arc cost, its right derivative is twice the arclength with y ≤ x minus the total arc length. Optimize the extremes separately at Σ max(0,Gᵢ(a)) = 2e and Σ max(0,−Gᵢ(b)) = 2e with one-sided interpretation for atoms. If they cross, pool to a common median. This is the convex one-dimensional optimality condition for each extreme after clipping. [Numerics](boundary.py) use weighted midpoint quadrature and bracket the derivative jumps.

## Which third readings cannot help?

Suppose the two baseline constants c⁺ > c⁻ strictly bracket both endpoint heights. On the upper arc suppose y crosses c⁺ twice transversally and exceeds it only between the crossings, and likewise for −y and −c⁻ on the lower arc. Thus y has no positive-length ties there. Orient both arcs counterclockwise starting from their respective initial node. On the upper arc the unique maximizing field starts at +e and ends at −e and has slopes +1,−1,+1. The lower arc uses reversed signs. Uniqueness follows from saturation of all terms of the dual bound, also at e=0 since both endpoint values then vanish.

Write a for the length to the first crossing on the given arc and l for its total length. The decreasing stretch on the upper arc has length l/2+e by integrating the derivative. Between crossings u(s)=e+2a−s, with s measured from the front. Exactly the interior points

    2a ≤ s ≤ 2a+2e

keep |u| ≤ e. These are between crossings because the first and final rising stretches have positive lengths. The lower arc obeys the same rule with s measured from the rear. Thus the interior interval of useless readings has **length 2e** on each arc, in the normalization |u′|≤1. A derivative limit M instead gives length 2e/M. For e=0 this is one point. Repeating either existing node never helps in the bounded worst case. At any other location the baseline maximum becomes unattainable and the new maximum is strictly smaller by compactness of the bounded equicontinuous feasible set. This also explains why the result does not require the maximum height to be at the arclength midpoint.

## Unit circle

Let t ∈ [0,π/2] be the normal direction folded into the first quadrant by reflection. Upper height is sin s, and s equals the normal angle in radians. Put

    d = π/2−e,     h = (π−2e)/3,     q = sin(d/2).

The two baseline constants are ±q. Hence the inactive interval is [d,π−d] on the upper half and its translate by π below. For 0<t<d, the constants on arcs [0,t], [t,π] and [π,2π] are

    a = sin(t/2),
    b = sin((π+t−2e)/4)  if t ≤ h,
        sin(d−t/2)       if t ≥ h,
    −q.

Indeed a is the first arc's ordinary median, between −q and b. The second arc's level b leaves arclength (π−t)/2−e below it. The ascending branch contributes up to t=h, after which only the descending branch contributes. The third arc has the fixed negative level −q. These values satisfy the jump-penalized optimality conditions. At t=d the two upper constants coincide, and the same pooled solution applies throughout the inactive interval.

Differentiate the optimal cost in t. Derivatives through the constants cancel by stationarity. Moving the cut gives |sin t−a|−|sin t−b|. On (0,h) this equals

    f(t,e) = 2 sin t − sin(t/2) − sin((π+t−2e)/4).

For 0 ≤ e ≤ 0.05, f is negative at zero, positive at h, and its t derivative is at least 1−1/2−1/4>0. On (h,d) the derivative of cost is b−a > 0. So the unique minimum per quadrant is the root of f=0. It varies continuously and strictly decreases in e, since the partial derivative in e is cos((π+t−2e)/4)/2 > 0. These formulas include the noiseless limit, with baseline radius 4(√2−1).

Immediately outside the inactive interval, at t=d−x with 0≤x≤d−h, the gain over baseline is the integral of b−a. This equals

    4 cos(d/2) [1−cos(x/2)] = cos(d/2) x²/2 + O(x⁴).

The onset is quadratic even at e=0. The expression concerns the boundary class only.

## Equilibrium comparison

For f(z) = a(z+c zⁿ), area is πa²(1+n|c|²)=π by integrating |f′|² over the unit disk. The perturbation of z has Lipschitz constant n|c|<1 before scaling, so f is injective. With z=exp(it), the normal angle is t + arg(1+n c zⁿ⁻¹). Its derivative is Re[(1+n² c zⁿ⁻¹)/(1+n c zⁿ⁻¹)] ≥ (1−n²|c|)/(1−n|c|)>0 by the extremal real part on the circle. Every requested outward normal occurs once.

Write h₀,hₓ,hᵧ for the zero-boundary solutions of −Δh=1,x,y in that physical domain. Pulling back to the disk multiplies the forcing by |f′|². A monomial zⁱ conjugate(z)ʲ in the transformed forcing contributes

    (r^|i−j| − r^(i+j+2)) exp(i(i−j)t) / [4(i+1)(j+1)]

to the height. Direct differentiation gives the prescribed Poisson equation and boundary condition. Its inward derivative on the unit circle is exp(i(i−j)t)/[2(max(i,j)+1)]. Divide by |f′| to obtain physical derivatives b₀,bₓ,bᵧ. The implementation uses the complex forcing x+iy. The resting volume V₀=∫h₀ is evaluated from the pressure solution by angular averaging, with d=|c|² and t=r²,

    V₀ = π a⁴/4 ∫₀¹ [(1−t+d(1−tⁿ))(1+n²d tⁿ⁻¹) + 2nd tⁿ⁻¹(1−t)] dt.

Use the pinned graph h=λ[h₀+δ(p h₀+v hₓ+w hᵧ)] for sufficiently small λ>0 and |δ|. The right-hand side of −Δh is strictly positive for sufficiently small |δ| at any fixed finite coefficients because the domain is bounded. Thus h is positive inside and the slope becomes uniformly small with λ. The derivative of (1−cos θ)/λ² with respect to δ at zero tends as λ→0 to u=b₀(p b₀+v bₓ+w bᵧ). This realizes every tested equilibrium tangent field, without making a finite-amplitude claim or assuming a fixed volume.

The boundary integral of |∇h|² nₓ/2 is ∫(Δh)∂ₓh by the divergence theorem applied to (∂ₓh)∇h−|∇h|² eₓ/2 and zero boundary height. Integration by parts gives λδv∫h. Differentiation at zero and division by λ² gives F=V₀ v. If M has the measurement rows b₀(b₀,bₓ,bᵧ), the optimal radius is e times the minimum ℓ₁ norm of weights solving Mᵀw=(0,V₀,0). This follows by linear programming duality. No solution means unbounded force on the tangent space. Fixing a coefficient simply removes its column. We enumerate independent row subsets, sufficient because a basic optimum after splitting weights into positive and negative parts has independent signed columns.

For the selected three-reading design the code solves for a force-maximizing corner of the error box, breaking zero dual weights in favor of +e. Derivatives along the boundary are evaluated on 16,384 angles. As a check between nodes, J=|f′|² and J⁵(1−|du/ds|²) is a trigonometric polynomial of degree at most 8n from the normal derivative formulas. For degree m, the Bernstein inequality bounds the second derivative by m² times the supremum norm. Taylor expansion at a maximum or minimum bounds the unsampled deviation by c times the supremum norm, c=(mπ/16384)²/2. The sampled absolute maximum divided by 1−c bounds that norm. The resulting lower checks are numerical, without directed rounding. They concern the selected extremizers, not inclusion of either entire class in the other.
