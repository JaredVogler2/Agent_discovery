# How much clipped solar energy can a linked battery recover? Sharp bounds for unknown inverter allocation

Methods draft for review • 2026-12-28 UTC

## Abstract

A photovoltaic generator and a battery can have the same reported ratings, coupling and support link yet recover different amounts of surplus solar energy. We derive sharp conditional bounds for a lossless model with identical photovoltaic loading per inverter, branch-local charging, proportional battery ratings and priority for direct export. Uniform allocation maximizes recoverable energy. Concentration at the two extreme allowed storage densities minimizes it. A sorted cut calculation also gives the optimum for an arbitrary specified layout. We applied the model to a synthetic day using 48 tightly DC-coupled rating sets from US EIA-860 in 2025. When the assumed export cap equaled photovoltaic AC nameplate, 22 allowed at least a 20% difference between extrema. Thirteen retained this gap throughout the top 5% of the cap range and five did at 90% of nameplate. These are feasible differences within a model. The survey does not establish actual export rights, internal wiring or recovered energy.

## What the survey resolves

[US EIA-860](https://www.eia.gov/electricity/data/eia860/) asks which generator a battery directly supports and distinguishes AC, DC, tightly DC-coupled and independent operation. The motivating idea of simply changing coupling type while holding those fields fixed fails. In the tight designation, the battery and PV are on the same side of an inverter and the battery cannot charge from the grid. The ordinary DC designation permits grid charging.

Schedule 3 allows grouping PV panels with similar characteristics. A support link identifies the unit whose power a battery is intended to firm or store. Neither the link nor the inverter-side designation gives a distribution of storage capacity over the unit's individual inverter branches. We consider one integrated storage facility serving one grouped PV generator. The alternatives respect the selected fields and impose the same coupling type. They are engineering scenarios with freely divisible internal equipment. They do not establish that a particular site could be rewired in this way or that all reporting and interconnection agreements would permit a proposed installation.

Work on [modular PV design](https://doi.org/10.1109/PEDG.2019.8807771), [clipping recovery](https://doi.org/10.1109/PEEIC47157.2019.8976581), [distributed batteries](https://doi.org/10.1109/TEC.2023.3301404) and [storage aggregation](https://arxiv.org/abs/2403.20104) motivates the narrower problem of sharp bounds from aggregate ratings. [Berkeley Lab](https://doi.org/10.2172/2440851) describes distributed DC-coupled installations near inverters. Its [2026 operations analysis](https://doi.org/10.2172/17430826) uses empirical points of interconnection where possible and otherwise the larger of PV and storage power. This gives our primary assumed limit in the selected cohort.

## Conditional model

The PV nameplate is A MW AC with D MW DC of panels. Battery nameplate, charge and discharge powers are B,C,R MW, and energy capacity E MWh. All are positive. Let M=max(B,C,R)≤A and ρ=M/A. Inverter branch i has AC capacity aᵢ, summing to A across branches. Its storage density rᵢ lies in [ℓ,1] with Σaᵢrᵢ=M. Each battery rating is divided in shares aᵢrᵢ/M. This convention bounds assigned battery power by inverter rating. It is a design restriction even when the charge converter bypasses the inverter.

In daylight hour t the PV input Pₜ=Dfₜ is allocated proportionally to aᵢ. The joint export limit is G≤A and the required direct export is Yₜ=min(G,Pₜ). A branch may simultaneously charge before inversion and export up to aᵢ, with their sum bounded by its DC input. Excess may be curtailed. The battery starts empty. There is no daylight discharge, AC charging, transfer among DC branches, auxiliary load, reactive obligation or conversion loss. Battery power and energy limits apply locally. The objective is to deliver as much accumulated charge as possible in H subsequent dark hours and end empty. A constant discharge rate per branch suffices if aggregate discharge fits HG and each branch fits its own energy and H-hour discharge limits. Comparing layouts always preserves the same direct daylight export.

## Sharp allocation bounds

**Theorem.** For any such profile and 0≤ℓ≤ρ, the greatest achievable shifted energy over finite branch layouts occurs at uniform density ρ. The least occurs with only densities ℓ and 1. If ℓ<1, the fraction of AC nameplate at density one in the minimizing construction is (ρ−ℓ)/(1−ℓ). If ℓ=1 only uniform allocation is possible. The bounds describe optimal dispatch for each layout.

**Proof.** Merge all branches by summing their schedules. Resource, inverter, power and energy inequalities add, and the common export constraints are unchanged. The single pooled branch can therefore do at least as well. Conversely any uniform partition implements the pooled schedule by proportional scaling.

For the opposite direction split branch i into two subbranches. Assign fraction (rᵢ−ℓ)/(1−ℓ) of its inverter and PV capacity to density one and the remainder to density ℓ. Their aggregate battery ratings agree with the original. Any feasible split schedule merges into a feasible original schedule. The split can only reduce the optimum. All split branches of a given density can be merged or divided proportionally without changing it. This leaves exactly the stated two types and weights for every starting layout. Both extrema are feasible. The fixed-layout cut below gives continuity as these two densities interpolate toward ρ at fixed sizes, so intermediate optimal values are attained as well. The claim allows the branch sizes to vary and need not hold sharply for a given indivisible inverter inventory.

**Closed form when ℓ=0.** Write Vₜ=min(A,Pₜ). If all storage is uniformly spread over AC share w and the rest is unpaired, the attainable energy is

    F(w) = min{ E, H min(G,R), Σₜ min[C, wPₜ, wPₜ+(1−w)Vₜ−Yₜ] }.

Indeed the unpaired share can export at most (1−w)Vₜ. The paired share must supply at least max(0,Yₜ−(1−w)Vₜ), which fits its inverter and solar input since Yₜ≤Vₜ. Delivering exactly that much maximizes paired DC headroom. Sum its capped hourly charge, stopping at the energy or night limit. Thus the sharp interval is [F(ρ),F(1)]. Its lower endpoint is at least ρF(1) since Vₜ≥Yₜ gives wPₜ+(1−w)Vₜ−Yₜ ≥ w(Pₜ−Yₜ), and all other caps also dominate their scaled counterparts. Equality at positive energy is possible, as in Figure 1.

**Specified layout.** A separate [derivation and independent check](cut.md) yields the exact flow cut. Let pᵢₜ=aᵢPₜ/A, uᵢₜ=min(pᵢₜ,Cᵢ), fᵢₜ=min(uᵢₜ,max(0,pᵢₜ−aᵢ)), bᵢ=min(Eᵢ,HRᵢ), and Kₜ=Vₜ−Yₜ. For each prefix J after sorting branches by decreasing density, including the empty prefix, compute

    Σ outside J bᵢ + Σₜ min(Σ in J uᵢₜ, Kₜ + Σ in J fᵢₜ).

Take the smallest of these and HG. Free local clipping f can be recovered before consuming shared diversion K. A flow network gives the displayed cut over arbitrary subsets. Once the hour vertices are fixed, the cost of including a branch divided by its positive assigned storage size is nonincreasing in density, while the alternative normalized cost is constant. Some minimizing set is therefore a prefix. The supplement proves the reduction including ties. Running prefix sums give work linear in the number of branch-hour pairs after sorting.

## Numerical and data checks

The [protocol](protocol.md) fixed the profile and data screen before numerical rows were examined. Twelve one-hour daylight factors rise through 0.10, 0.25, 0.45, 0.65, 0.80 and 0.95 and then reverse. The night lasts 12 hours. We checked linear programs on 124 nonzero assignments of three branch densities from 0 to 1 in quarter steps, with AC sizes (1,2,3) MW, three loading ratios, three export caps and two rating patterns. We tested both the original and the transformed assignments (rᵢ+ρ)/2. This gives 4,464 allocation tests. The [registered cut extension](cut-plan.md) verified all subset cuts against sorted prefixes with rational arithmetic. In 13,392 synthetic comparisons and 1,998 rating-based scenario endpoint comparisons, the maximum absolute disagreements with the independent calculation were below 9 × 10⁻¹⁵ and 1.2 × 10⁻¹³ MWh respectively.

We screened the annual Operable tabs for plant codes with exactly one operating PV and one operating battery, requiring an affirmative support flag, a unique matching first link and no additional links. We did not assume a shared plant code implied a connection or exclude all other technologies. Of 439 shared plant codes in 2025, 32 had multiple relevant units, 54 lacked a unique coupling designation and 210 were AC-coupled. Another 25 had mismatches, missing direct support or incompatible ratings, leaving 48 tightly coupled and 70 ordinary DC records. See the [audit](audit.txt). For ordinary DC systems we impose the same no-AC-charging rule only as an operational scenario.

|Panel|Eligible|Positive upper bound|Gap ≥20%|Gap ≥20% with ℓ=ρ/2|
|---|---:|---:|---:|---:|
|2025 tight|48|48|22|9|
|2024 tight|47|47|21|8|
|2025 ordinary DC|70|67|39|14|
|2024 ordinary DC|57|56|33|11|

The table uses G=A. Gap is the difference of the two endpoint energies divided by the upper value, defined only when positive. The primary prediction required at least five tight records and one material gap in 2025. Both conditions held. Requiring storage on every inverter branch still allowed nine material gaps. Every 2024 tight plant code recurred in the 2025 tight sample, so these years provide no independent site replication.

![Two branch allocations and sensitivity of the count of material gaps to the assumed export limit](figure.svg)

**Figure 1.** A uses the ratings of 2025 plant code 63913 for hypothetical equipment layouts. Neither layout is an observation. Two hours at 247 MW DC and two at 208 MW DC create 110 MWh beyond a 200 MW AC ceiling. Equal allocation permits recovery of all 110 MWh. Concentration on one quarter of the inverters permits 27.5 MWh. Under a half-mean density floor, the lower optimum over freely sized branches rises to 72.29 MWh. B counts material gaps by assumed export limit.

## Dependence on export rights

For 2025 tight records, summing the separate site scenarios gave 345.66 to 590.00 MWh at G=A. The corresponding ranges were 935.55–935.98 at G=0.8A and 1,085.65–1,086.07 at G=0.6A. These figures count only night delivery. Tightening the cap reduces the direct export obligation and can redirect more branch production to storage. A larger amount shifted does not imply more total energy delivered.

After the three scenarios we [specified an exploratory check](cap-plan.md) over the whole range 0.6≤G/A≤1 for the 48 tight records. We partitioned by hourly minima, energy and discharge caps, and the 20% equality using rational arithmetic on reported decimals. We evaluated all breakpoints and interval midpoints and checked two further caps against the dispatch programs. The largest discrepancy was below 5.7 × 10⁻¹⁴ MWh. In this panel every nonempty material-gap set was a single interval ending at 1. Of the 22 affected examples, 13 remained material throughout [0.95,1] and five at 0.90. None remained at 0.80. These are model-dependent cap intervals, with no claim that connectivity of the material set holds for every profile.

## Implications and limitations

For an initial screen, a small distance between the two endpoints bounds the value of collecting more internal allocation detail **under these assumptions**. A wide interval calls for checking export rights and inverter-level storage distribution before treating pooled recovery as achievable. Requesting only a battery-to-generator ID would leave this uncertainty. Given individual branch allocations, the prefix formula resolves this simplified dispatch problem.

Actual POI limits, clipping, availability, degradation and battery controls were not measured. AC nameplate is a proxy for inverter capability. DC net rating at standard conditions does not fix actual generation. Internal converters may share a DC bus, have unequal durations, face nonuniform irradiance, serve other units or operate under further limits. Such systems need different constraints. A real facility's night delivery need not fall in these conditional intervals. Input rounding is treated as exact for the rating exercise. The records are purposively selected and the hourly profile is artificial, so the counts and sums are descriptive stress tests without population uncertainty claims.

[Reproduction guide](README.md) · [Search and source details](sources.md) · [Fixed-layout proof](cut.md). AI-generated draft for human review. Potential venue is *Solar Energy*.
