# Additional prediction before investigator results

2026-12-28 UTC. The lead proposes an exact value for **any fixed allocation** under the registered dispatch assumptions. No numerical results seen. The upper envelope of direct export in hour t is min(A,Pₜ). The withheld part Kₜ=min(A,Pₜ)−Yₜ can be redirected globally, in addition to clipped energy available locally.

Let pᵢₜ=aᵢPₜ/A, sᵢₜ=max(0,pᵢₜ−aᵢ), uᵢₜ=min(pᵢₜ,Cᵢ), fᵢₜ=min(sᵢₜ,uᵢₜ) and bᵢ=min(Eᵢ,H Rᵢ). Predict the dispatch optimum is the lesser of HG and the minimum over branch subsets J of

    Σ outside J bᵢ + Σₜ min(Σ in J uᵢₜ, Kₜ + Σ in J fᵢₜ).

Further predict that testing only prefixes sorted by decreasing storage density suffices, including the empty set. The formula suggests a flow cut. Hold fixed the choice of which term attains each hourly minimum, then each branch enters independently by comparing its available sum with bᵢ. Dividing by its positive storage share should give a monotone criterion. Include zero-density and tied cases. This extension assumes identical per-unit generation and proportional ratings.

Check every registered synthetic fixed allocation, also at half-mean floor. Enumerate all subsets and compare against prefixes using exact rational arithmetic. Verify uniform and concentrated values against the registered formula at floor zero and check both floor enclosures. Compare the fixed allocation values to investigator LP records if available. A discrepancy suspends the corresponding claim pending diagnosis. Test public rows as separate illustrations under the stated assumptions.
