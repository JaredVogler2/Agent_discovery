# How much usable battery capacity can signed energy summaries conceal?

*Methods note for review. Authorship and priority unresolved.*

## Abstract

A cyclic dispatch is logged as one signed energy integral per bin. We derive the greatest possible range of stored energy over all compatible power traces with fixed charge and discharge efficiencies, unequal per-bin rate limits and no standby loss. We show why allowing the initial charge to depend on the trace changes the answer by up to a factor of two. An exact algorithm takes $O(n\log n)$ arithmetic operations across n bins. Exact tests against trace enumeration and continuous polytope vertices found no discrepancies. The target is the capacity implications of missing telemetry under a specified model. Real-world prevalence and practicality have yet to be measured.

## Motivation

Chronology matters for representing storage [1]. For a known trace the range of cumulative energy is already used to size storage [2]. We consider a different information set. An operator retains signed bin energies and knows the battery returned to its starting energy. How large could the usable capacity required by its actual, now unobserved dispatch have been? Gross charging is unknown even with exact signed integrals. At nonunit round-trip efficiency, every additional unit of throughput affects terminal balance, constraining all bins jointly. A model of this kind can audit a cyclic control schedule [3]. It does not apply automatically to consumption or generation data alone.

## Method

Let $a$ be stored energy per external charge unit, $b$ the internal withdrawal per external discharge unit, $0<a\le b$. In bin i of length $T_i$ with positive charging and discharging rate caps $C_i,D_i$, observed energy $A_i$ equals gross charge $U_i$ less gross discharge. Gross charge lies between $L_i=\max(0,A_i)$ and $H_i=C_i(D_iT_i+A_i)/(C_i+D_i)$. If $a<b$, enforcing zero drift fixes total gross charge at $K=b\sum A_i/(b-a)$. If $a=b$, require zero net external energy and use upper bounds for maximizing range.

For any realized trace let its cumulative internal change be s. With trace-specific initial charge the required capacity is the range of s. Let M be the largest such range. Evaluate M as a maximum rise over a circular interval. Put all charging of the two boundary bins inside the interval and all their discharging outside. To allocate gross charge above its lower bounds, prioritize the boundary bins, then untouched bins, then fully included interior bins. Same-bin candidates use either that bin's total stored charge or its total withdrawal. A sliding window of candidates with two segment trees reduces the direct quadratic scan to $O(n\log n)$ operations with $O(n)$ storage. See [derivation and proof](proof.md) for exact scores, feasibility, integer adaptation and complexity.

Two baselines distinguish decision problems. **E** maximizes range at the observed bin boundaries only. This uses the correct intermediate net changes for each candidate cycle, even under losses. **J** takes the greatest peak minus deepest trough across potentially different traces. It is the sharp requirement for one common initial charge before the trace is known. Always $E\le M\le J\le 2M$. The final inequality is tight for one bin whose positive and negative contributions can occur in either order.

## Evidence

The [primary design](protocol.md) grouped every compatible sequence of signed unit ticks for eight bin configurations by net integrals and scaled conversion pair. Exhaustive checks included infeasible profiles. A [separate review](review.md) used count triples and multinomial weights, also verifying all retained witnesses. The entries below count profiles, not independent observations.

|a,b|Feasible of 5,824|E below M|J above M|J above M with disjoint extremum bins|
|---|---:|---:|---:|---:|
|1,1|552|482|5|0|
|2,3|669|443|130|57|
|4,5|484|386|129|100|
|3,5|440|282|157|109|

All feasibility decisions and maxima agreed exactly. For (3,5), bins of lengths (3,3) and integrals (−1,2) require 5/2 charging ticks, impossible even though that value lies between summed integer gross bounds. Divisibility is specific to unit ticks.

For three bins of length 3 with integrals (−1,1,1) and (a,b)=(2,3), there are 81 feasible traces. The largest endpoint range E is 4. The greatest within-trace range M is 6. The highest peak is 3 and deepest trough −6, so J is 9. The peak occurs in the last bin, the trough in earlier bins. The extremes cannot coexist because gross charge across the three bins totals only 3 ticks, limiting every rise to 6. The traces below are separate alternatives.

![Two incompatible extremizers](figure.svg)

The [continuous extension](extension-protocol.md) used unequal caps. We solved for extreme feasible charge and discharge durations and checked both orders per bin. The formula agreed with all 5,058 decisions, including 293 feasible profiles. Under 81% efficiency with $a=9/10,b=10/9$, lengths (1,2,1), charge caps (2,1,3), discharge caps (1,3,2) and integrals (2,−4,3), M is 90/19 and E is 9/2. Higher efficiency constrains admissible net external energy to a narrow interval. At 90.25% efficiency only the zero profile in each continuous design was feasible on the integer integral grid, a weak check at this efficiency.

The [faster scan](fast-protocol.md) matched all earlier labels and agreed with the quadratic method on 135 additional feasible fractional-energy cases through 256 bins, including nonzero cases at both lossy efficiencies. The two algorithms share the score derivation. The fractional cases test implementation consistency, with the separate vertex method providing small-design evidence. There are no timing or empirical estimates in these results.

## Limits and next test

No independent noise, missingness mechanism or probability distribution is assumed. Exact agreement over the grids does not establish real operating frequencies. Charging and discharging may alternate without ramp or switching delays. Leakage, spills, nonlinear losses, reserve rules and uncertain terminal drift can change feasibility and capacity. The model sizes usable energy only, with no conversion to nameplate capacity or aging allowance. A decisive application test would use independently logged terminal power and endpoint state of charge, evaluate closure residuals against metering tolerance, and only then compare inferred bounds with a held-out high-frequency range. Equivalent algorithms in reservoir sizing and inventory theory remain a priority risk. Potential venues after that validation include *Journal of Energy Storage* and *Electric Power Systems Research*.

## References

1. [Merrick, Bistline and Blanford, On representation of energy storage in electricity planning models](https://arxiv.org/abs/2105.03707).
2. [Zhang, Kumar and Xie, The Transmission Value of Energy Storage and Fundamental Limitations](https://arxiv.org/abs/2407.09428), equations 18–19.
3. [PyPSA storage unit constraints](https://github.com/PyPSA/PyPSA/blob/715ffe853adb176d95b4e0f955997d8e32e9c6df/pypsa/optimization/constraints.py), implementation context for cyclic operation and efficiency.

[Search ledger and access limits](sources.md) · [Reproduction](reproduce.md)
