# T1 follow-up • Carry truck load and all station inventories

The June panel and outcomes are known. The [first design](protocol.md) gave 544 necessary exception units for one truck versus 57 under handling alone. That failed the 916-unit test. No LP outputs inspected. Does carrying inventories across overlapping windows close the gap?

Use the same hourly inputs, free starting and ending inventories, one truck Q=20, H=120 handlings per hour, zero travel, and continuous bike quantities. Let x be bounded station inventories, y bounded truck inventory, d the hourly retained net returns. Allow signed ordinary station-to-truck flows q and ordinary outside-to-truck flow r at each hour. Minimize the sum of absolute station and truck exceptions e,g subject to

    x[i,t+1] = x[i,t] + d[i,t] − q[i,t] + e[i,t]
    y[t+1] = y[t] + Σ_i q[i,t] + r[t] + g[t]
    Σ_i |q[i,t]| + |r[t]| ≤ H

Primary follow-up prediction: the LP lower bound strictly exceeds 916. Secondary: improvement strictly over 544. Report both regardless. Repeat with capacities inflated to 125% (rounded up) and 200%, as well as baseline capacities with H=240 (faster service) and H=60. No route feasibility inferred. This is an explicitly result-motivated refinement on the same month.

Solve directly or by an equivalent compressed dual. With signed station prices λ, truck prices μ in [−1,1], hour price h≥max(|μ|,max_i |λ_i−μ|), a dual lower bound is

    Σ λ d − Σ_i C_i V(λ_i) − Q V(μ) − H Σ h,

where V sums positive downward jumps after extending paths by zero before and after. Use LP numerics only to find witnesses. Certify lower bounds by rational rounding and recomputation. If using compression, prove the reduction and compare against direct LP on small deterministic cases. Candidate compression uses interval second differences of the original pickup and delivery requirements and minimum nonnegative price on each interval, capped at 1. Report actual gap or unresolved status if close to thresholds. No inference from solver tolerance alone. Test monotonicity and compare the original interval bound accounting for its integer floors.
