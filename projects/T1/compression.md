# Why the hourly LP reduces to minimum prices on intervals

This supplement derives the compression used in [dual.py](dual.py). It applies to finite horizons, nonnegative capacities and handling limits, free initial and terminal stocks, signed ordinary handling and unit absolute penalties as in [the follow-up](lp-plan.md). There is no assumption that a fractional solution implements an integer route.

## Prices

Let V(z) be the sum of all downward increments (positive parts of previous minus next), padding the path with a zero at each end. Then V(−z)=V(z). Write station balances as d−q+e−Δx=0 and truck balances as Σq+r+g−Δy=0. Multiply these by hourly prices λ and μ respectively and add to the exception objective. Minimizing over signed exceptions imposes |λ|,|μ|≤1. Minimizing over bounded stocks contributes −C V(λ) at each station and −Q V(μ) for the truck, by collecting coefficients at each time boundary. The ordinary flows in each hour have an absolute sum bound H. Minimizing their linear cost subtracts H h where h dominates |μ| and every |λ−μ| at that hour. The primal admits finite exception-only solutions and is bounded below, so linear programming duality gives equality after maximizing

    Σ_i λ_i·d_i − Σ_i C_i V(λ_i) − Q V(μ) − H Σ_t h_t .

It suffices to use 0≤h≤2. For fixed μ,h with h≥|μ|, each station price lies between −v and u where u=min(1,h+μ), v=min(1,h−μ) coordinatewise.

## Separating signs

For one station define B(d,u) = max over 0≤z≤u of z·d−C V(z). The station value is exactly B(d,u)+B(−d,v). Splitting λ into its positive and negative parts gives one inequality because V splits additively at zero. Conversely subtract the two independent nonnegative maximizing paths. This respects the box, and V of the difference is at most the sum, proving the reverse inequality.

## Constant-price intervals

For a subset A of hours let f(A) be the sum of returns minus starts on A less C times its number of contiguous components. On [a,b) write P_i(a,b) for the maximum f over all subsets of that interval, allowing the empty set. This is upward truncated variation of the cumulative net series with threshold C. It equals the pickup count from the empty-start clamped replay.

To see this, let F be the best subset value on a prefix and G the best value ending at the last hour, starting with 0 and −∞. For next net d, update G' = d+max(G,F−C) and F'=max(F,G'). If the inventory before the hour is x=max(0,C+G−F), it starts at zero and never exceeds C. Then F'−F=max(0,x+d−C) and the new inventory is x+d clipped to [0,C]. This proves the recurrence. Every interval component forces at least its net rise less C in pickups by inventory conservation. Summing over disjoint components proves necessity. The replay attains the count when net changes alone matter and interventions are unrestricted. Negating d gives the corresponding delivery result.

## Variable prices

For a nonnegative path z, integrating f({t:z_t≥s}) over 0<s≤1 yields exactly z·d−C V(z), since each component contributes one downward crossing. For fixed s, a permitted set must lie inside U_s={t:u_t≥s}. The best subset value is the sum of P_i on the components of U_s.

The levelwise optima can be attained simultaneously. The component count is submodular because it equals |A| minus the number of adjacent pairs wholly in A, each such pair indicator being supermodular. Hence f is supermodular. Among maximizing subsets of an allowed set, the union of all maximizers is again optimal. For nested allowed sets, intersect the smaller optimizer with the larger optimizer and take their union. These are admissible respectively in the smaller and larger problems. Supermodularity forces equality of total scores, hence the largest optimizers are nested. Integrating their indicators therefore yields a feasible z with the desired level sets up to endpoints of measure zero.

## Compression

Sum P_i across stations to get P. Set P=0 on empty or reversed intervals and form the mixed differences

    W(a,b)=P(a,b)−P(a+1,b)−P(a,b−1)+P(a+1,b−1),  a<b.

They are nonnegative. Starting the replay an hour earlier gives a nonnegative stock at the later start, monotonicity of clipping preserves its order, and the extra overflow in the final hour is nonnegative. Length one follows directly. Telescoping shows P on any interval equals the sum of W over its subintervals. Thus when summing over components of U_s, each W contributes exactly when its whole interval is inside U_s. Integration gives

    Σ_i B(d_i,u) = Σ_{a<b} W(a,b) min_{a≤t<b} u_t.

Use the same construction on opposite nets with v. This formula eliminates all station prices. For each nonzero weight, maximize a bounded variable beneath the interval prices, attaching its nonnegative weight as objective coefficient. Recursively share bounds for subintervals by covering a length n>1 with left and right aligned blocks of the largest power of two strictly less than n. Overlap is harmless for minima. Unit intervals enforce z≤h±μ. Auxiliary variables above each positive truck price drop carry objective penalty Q. This exactly implements the compressed maximization.

## Certification

For the lower bound, round μ,h to millionths, enforce h≥|μ| and recompute the interval formula with integers. For an upper bound, express the compressed problem as minimizing c·x with Ax≤b and finite boxes [l,u]. For any vector y≤0 the expression

    y·b + Σ_j min(l_j (c−Aᵀy)_j, u_j (c−Aᵀy)_j)

is a lower bound on the minimum by adding y·(b−Ax) and minimizing on the box. Negate to bound the original maximum above. [Code](dual.py) rounds LP inequality marginals to nonpositive millionths, then evaluates this expression by integer arithmetic. Thus even erroneous numerical prices could only widen the resulting enclosure. Both bounds agree for every [reported case](dual.txt). A [separate verification](price_check.py) optimizes λ over just −1, 0, +1 by station for the supplied prices, and achieves the same lower bounds here. No general sufficiency of three states is assumed.
