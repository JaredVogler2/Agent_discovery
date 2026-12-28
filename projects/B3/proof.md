# Exact inverse map, including timing boxes

## Decay envelope and matching

Use the notation in [the protocol](protocol.md). Let q=βA(0)^p/α and h=q/(1+q). Direct substitution gives

    (A(0)/A(t))^p = (1+q) exp(λt) − q,    λ=pα.

For q>−1 the right side increases from one, so A decreases strictly to zero. A strictly increasing detector preserves and reflects equality. The equality of the direct signal at s with the attenuated signal at t therefore reads

    Y = a X + b,    X=exp(λt),   Y=exp(λs),
    a=g^(−p)>1,     b=(1−a)h > 1−a.

These are necessary and sufficient for the reported matches. For a compatible (λ,a,b), recover α=λ/p, g=a^(−1/p), h=b/(1−a), q=h/(1−h). Any A(0)>0 is allowed, setting β=α q/A(0)^p. Absolute β needs an amplitude scale. With a single unattenuated trace from any such model, any other strictly decreasing envelope fits by composing the trace with the inverse of the proposed envelope. The resulting increasing function on the amplitude range extends above that range.

### Exact delay sign and calibration

Write D(t)=s(t)−t. Then

    D(t)=log(a+b exp(−λt))/λ.

Its derivative has the sign of −b, hence of β. Constant delay for two distinct anchors forces β=0. For two exact matches known gain fixes λ from the common slope

    (exp(λs₂)−exp(λs₁))/(exp(λt₂)−exp(λt₁)) = a.

The left side increases strictly. Indeed the log derivative of a difference for endpoints l<u equals 1/λ plus the mean of v with density proportional to exp(λv) on [l,u]. This mean increases with either endpoint. Both endpoints for the numerator are strictly later than those for the denominator. Check b>1−a after solving. This gives uniqueness when compatible.

For a triple of increasing times z₁,z₂,z₃ let

    R(z;λ) = (exp(λz₃)−exp(λz₂))/(exp(λz₂)−exp(λz₁))
           = (exp(λv)−1)/(1−exp(−λu)),

where u=z₂−z₁ and v=z₃−z₂. At fixed λ, R decreases in u and increases in v. Its logarithmic derivative in λ is

    v/(1−exp(−λv)) − u/(exp(λu)−1).

This increases strictly in both u and v by exp(x)>1+x for x≠0. Consequently the ratio R(s;λ)/R(t;λ) crosses one at most once unless the two gap pairs coincide. If both gaps grow (or both shrink), the ratio increases (or decreases). If the gaps change in opposite directions the ratio stays on one side. Equalities in one gap alone are harmless. Identical gap pairs give a constant delay.

Collinearity of three exact matches requires equality of the ratios. Nonzero β changes both gaps strictly in the same direction, so a compatible triple determines λ uniquely, then a,b by line fitting. For constant delay D only a=exp(λD), b=0 is learned, leaving λ free up to the gain band. Conversely a nonlinear pair with a strictly interior gain allows nearby λ by continuity of its fitted slope and intercept. Thus two matches alone cannot generally self-calibrate.

## Sharp feasibility with time uncertainty

For a trial λ>0, transform the anchor and match boxes to [x_i,X_i] and [y_i,Y_i] by exponentiating each endpoint with λ. The gain band becomes [a₀,a₁]⊂(1,∞). A positive-slope line intersects rectangle i iff

    y_i−a X_i ≤ b ≤ Y_i−a x_i.

Independent boxes let us choose the points separately. Intersecting all bounds gives exactly

    A = max(a₀, max_(i<j) (y_j−Y_i)/(X_j−x_i)),
    B = min(a₁, min_(i<j) (Y_j−y_i)/(x_j−X_i)),
    C = min_i (Y_i−1)/(x_i−1).

Feasible slopes are [A,B] intersected with a<C. The strict condition follows from b>1−a. Empty pair extrema are ignored. Thus feasibility is A≤B and A<C. For a selected slope choose b in the displayed common interval above 1−a. These formulas also give all h. More explicitly for that a take

    max_i (a x_i−Y_i)/(a−1) ≤ h ≤ min_i (a X_i−y_i)/(a−1),    h<1.

Both bounds increase with a since y_i>X_i. The projected h set is an interval by connectedness of the convex (a,b) section and continuity of h. Its minimum uses A and its supremum uses the limit at min(B,C), capped at one. If C≤B the limit is one and excluded, otherwise the supremum below one is attained. Map back by q=h/(1−h).

For an experiment known feasible, β=0 is possible exactly when all original delay intervals [s lower−t upper, s upper−t lower] share a point D. Choose any allowed a and λ=log(a)/D. Otherwise two disjoint delay intervals force the sign by time order.

## Why the rate set cannot have holes

Consider individual planar halfspaces in (a,b) for a fixed λ. By planar Helly, emptiness is witnessed by at most three halfspaces, including when the physical inequality is strict. Regard b>1−a as a strict lower constraint at virtual times t=s=0. The other lower constraints are points (X_i,y_i) and upper constraints are points (x_i,Y_i). For any lower and upper, eliminating b gives a lower bound on a when the lower point is to the right of the upper point, and an upper bound when it is to its left. Same-index lower bounds on a are nonpositive or vacuous.

Thus there are only two ways the halfspaces can conflict.

1. A gain bound conflicts with a pairwise slope bound, including an upper bound from the virtual point. Such slopes increase strictly with λ by the weighted-mean argument. The virtual pair has the same left time zero and strictly later right time, still sufficient.
2. One lower between two uppers lies above their chord, or one upper between two lowers lies below their chord. Require strict separation from coincidence with the chord if the virtual point occurs. Indeed three data halfspaces can conflict only by producing opposite slope bounds, hence the shared point is in the middle. A repeated index would contribute only a vacuous or nonpositive lower bound, while upper bounds are positive. Each chord test is a comparison of R for the selected match times with R for the corresponding anchor times. The numerator and denominator time lists separately increase by the window ordering. The ratio argument proves each such test has interval solution set in λ.

This enumeration is implemented in [geometry.py](geometry.py). Intersect all these intervals, respecting strict endpoints. This proves the compatible λ set is an interval and yields a way to find boundaries by scalar root isolation. If the intersection is empty then one test fails everywhere or two test intervals are disjoint, so at most six matches suffice.

## Tight certificate sizes

This [follow-up](small.md) uses a topological Helly argument. Work in the convex parameter domain Ω defined by λ>0, a in its fixed band and b>1−a. Its dimension d is three, or two for fixed a. Each match defines a relatively closed subset F_i of Ω because its two inequalities are continuous and non-strict. Every nonempty intersection of one or more such sets is contractible. Indeed its λ projection is an interval. A continuous section uses the smallest slope A and the largest available intercept min_i(Y_i−A x_i). These are continuous functions of λ and satisfy the strict constraint. First contract every section at fixed λ to this selected point by linear interpolation in its convex fiber. Then contract the graph over the interval to a single point by moving λ linearly in the interval. No endpoint compactness is required.

Take a minimal infeasible family of n matches. The case n=1 is trivial. Construct a continuous map f from the (n−1)-simplex to Ω taking each facet i into F_i. At vertex i choose a solution of all matches except i. Extend over faces by increasing dimension. The boundary of any proper face has already mapped into the intersection for the facets containing the face. This intersection is nonempty and contractible, so the map extends to the face by coning with the contraction. Finally extend over the simplex using convexity of Ω.

For z∈Ω take its distances to the n sets and divide by their sum, obtaining G(z) in the simplex. The denominator is positive because each F_i is closed relative to Ω and they have empty intersection. On the compact image of f it has a positive minimum, so G is Lipschitz there. The composition G∘f takes each face into itself, and is therefore onto. To see this, for any interior target y, apply Brouwer's fixed point theorem to the Euclidean projection of x+y−G(f(x)) onto the simplex. At a fixed point x the vector y−G(f(x)) has equal components on the positive coordinates of x and no larger components elsewhere, by the projection inequality tested against the vertices. A zero coordinate of x would have positive component there by face preservation, forcing all positive-coordinate components positive and contradicting zero sum. Thus x is interior and all components vanish. Compactness gives the boundary as well.

If n−1>d the image of a bounded subset of d-space under a Lipschitz map has zero (n−1)-dimensional volume, by covering with cubes of side ε and sending ε to zero. This contradicts surjectivity. Hence n≤d+1.

**Sharpness.** Take d+1 exact matches at distinct positive times from a nonlinear model, with gain in the interior when variable. Each d-subset has a unique compatible rate. At that solution the defining slope derivative for pairs or log-ratio derivative for triples is nonzero by the strict comparisons above. Under a sufficiently small change to the final s, every d-subset therefore retains a solution by the implicit function theorem and strict physical slack. The first d matches still force the original parameters, which fail the altered last point. Thus no smaller universal bound suffices. [Interval sign tests](small.py) check the specified finite perturbations separately.

## Power and gain errors

The match relation depends on (λ,a,h) alone. For any replacement power p' choose α'=λ/p', g'=a^(−1/p') and q'=q. Positive powers applied to the latent amplitude can be absorbed by changing H. With known g, a nonlinear triple instead fixes p=−log(a)/log(g). In particular, replacing p=2 by p=1 at g=1/2 would require the incompatible slope 2 instead of 4. Under free calibration it works at g'=1/4. If β=0 any p with unchanged α,g gives the same linear decay.

A linear alternative with the same α but variable gain requires g_i=exp(−α(s_i−t_i)). In the synthetic cubic series, (g_i/g)²=1/(1−3h·2^(−t_i)/4). The drift test is thus an exact rational comparison to the squared tolerance endpoints. This tests one specified rival, without excluding other drifts or unknown nonlinear channel mismatches.
