# Exact recovery for a specified storage distribution

This lead extension was [registered](cut-plan.md) before investigator outcomes. [Public inputs](ratings.csv) describe ratings. Actual dispatch and physical branch layout are unknown.

## Reduction to a cut

At hour t start by exporting each branch's maximum min(aᵢ,pᵢₜ). The required reduction is Kₜ. Charging cᵢₜ consumes at least max(0,cᵢₜ−sᵢₜ) of that reduction. For 0≤cᵢₜ≤uᵢₜ it suffices and is necessary that

    Σᵢ max(0,cᵢₜ−sᵢₜ) ≤ Kₜ.

After charging, curtail any excess export capability. At night a vector of accumulated charges is feasible precisely if each entry is at most bᵢ and their sum is at most HG. Serve each branch evenly over H hours. Storage constraints hold throughout daylight by monotonicity.

A source feeds each hour through capacity Kₜ, and each hour feeds branch i through capacity uᵢₜ−fᵢₜ. Give each branch a direct source arc of capacity Σₜ fᵢₜ. This flow can be distributed freely among the indicated hourly capacities, since they are separate from the diversion capacities. Connect branch i to a collector by capacity bᵢ and collector to sink by capacity HG. Each schedule routes the part up to f directly and any remainder through its hour. Conversely any flow yields a feasible schedule by the preceding inequalities.

A cut leaving the collector on the source side has minimum cost HG. Otherwise let J be the branches on the sink side. Other branches cost bᵢ, while J costs its direct arcs. Each hour pays the lesser of Kₜ and the sum of diversion capacities into J, according to its side. The max-flow min-cut theorem gives the registered formula.

## Only prefixes are needed

Fix all hour vertices in an optimal cut. Each branch may independently pay either bᵢ or a sum of terms, one per hour, paying uᵢₜ when the hour is on the source side and fᵢₜ otherwise. Divide by aᵢrᵢ for positive densities. The first option becomes constant. Each summand of the second option is nonincreasing in rᵢ since

    uᵢₜ/(aᵢrᵢ) = min(Pₜ/(Arᵢ), C/M)
    fᵢₜ/(aᵢrᵢ) = min(max(Pₜ/A−1,0)/rᵢ, C/M).

Thus the sink-side branches can be a prefix by decreasing density. Break equal-cost ties consistently and leave zero densities on the source side for free. Reoptimizing the hour placement for this prefix preserves optimality. After sorting, maintain running sums for each hour to evaluate all prefixes in linear time per hour. The [reference implementation](cut.py) recomputes sums for readability and checks every subset on the synthetic panel. This monotonicity argument needs proportional storage ratings and uniform generation per AC unit.

The [synthetic checks](cut.txt) include 4,464 allocations. The [ratings check](ratings_check.txt) lists year, coupling, ten times cap fraction, record count, positive upper outputs, count losing at least 20% under the concentrated design and corresponding count with the half-mean density floor. These are conditional comparisons under one daily profile.

Run `python3 -B compare.py` to check both LP tables after the investigator calculations. All 13,392 synthetic value comparisons agreed within 9 × 10⁻¹⁵ MWh and all 1,998 field-rating scenario endpoints agreed within 1.2 × 10⁻¹³ MWh on this platform. Some endpoints are also checked by the investigator using the analytical expression. The lead verification uses the extracted ratings as given.

## Supplementary title search

The lead checked the first six Crossref bibliographic titles per query on 2026-12-28 UTC.

- DC coupled PV storage inverter loading clipping recovery shared interconnection battery sizing curtailment
- battery allocation multiple inverter solar photovoltaic DC clipping energy storage branch

Candidates included work on [PV clipping](https://doi.org/10.1109/peeic47157.2019.8976581) and [inverter architecture](https://doi.org/10.1109/tec.2018.2873664). This additional metadata check leaves priority unresolved.
