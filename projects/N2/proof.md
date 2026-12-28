# Sharp temporal drift bounds with uncertain discharge and stage

Each observation i lies at time tᵢ, with allowed discharge interval [aᵢ,bᵢ] and stage interval [Lᵢ,Uᵢ]. Times are distinct. Let dᵢⱼ=|tᵢ−tⱼ|. Write i≼j when i≠j and bᵢ≤aⱼ. This says every allowed discharge at i is at most every allowed discharge at j. A tie of two exact equal discharges imposes both directions.

We model stage as H(t,q)=G(t,q)+z(t). At each time G is nondecreasing in discharge. At each discharge G is r-Lipschitz in time and the same z applies to all discharges, s-Lipschitz in time. All results allow flats, no prescribed hydraulic intercept, and arbitrary spatial slopes. The rate of H is bounded by r+s. The decomposition is generally nonunique.

## Feasibility theorem

A solution exists exactly when values zᵢ satisfy

1. zᵢ−zⱼ ≥ Lᵢ−Uⱼ−r dᵢⱼ whenever i≼j.
2. |zᵢ−zⱼ|≤s dᵢⱼ for consecutive observations in time order.

Necessity follows by monotonicity, then the Lipschitz bound at a fixed discharge. For sufficiency, write lᵢ=Lᵢ−zᵢ and uᵢ=Uᵢ−zᵢ. Require qⱼ<qᵢ exactly as a constraint whenever lᵢ−uⱼ>r dᵢⱼ. Each such directed edge j→i increases l strictly. Two consecutive strict edges imply the direct strict edge by u≥l and the triangle inequality. Thus the relation is acyclic and transitive. Condition 1 implies aⱼ<bᵢ for every such edge.

Let ε be the smallest positive separation of distinct discharge endpoints divided by n+1, taking any positive value if there is only one distinct endpoint. In increasing l order set qᵢ to the maximum of aᵢ and qⱼ+ε over incoming edges. Any increase above aᵢ originates at an ancestor's lower bound aₖ, plus at most (n−1)ε. Transitivity implies aₖ<bᵢ, so qᵢ≤bᵢ. With one distinct endpoint there can be no strict edges. The selected discharges now satisfy

    qⱼ≤qᵢ  implies  lⱼ−uᵢ ≤ r dᵢⱼ.

Take G(t,q) to be the maximum of a low constant ≤ min lᵢ and the terms lⱼ−r|t−tⱼ| over qⱼ≤q. At a selected point it includes its own lower bound and never exceeds the adjusted upper bound. This is nondecreasing in q and r-Lipschitz in t. One may interpolate linearly between the selected distinct discharge knots at every time, holding the outside endpoints constant. The weights do not depend on time, preserving the rate bound. Interpolate z linearly in time with constant end extensions. This constructs a continuous solution. Large fitted discharge slopes can be physically implausible. They are allowed by this model.

## Dual certificates

With s=0 the common shift is constant. The minimum r, called F, is the maximum of zero and (Lᵢ−Uⱼ)/dᵢⱼ over i≼j. With r=0, write the inequalities as edges j→i with lower-bound weights Lᵢ−Uⱼ for ordered discharges and both directions between time neighbors with weights −s dᵢⱼ. A feasible potential exists exactly when there is no positive cycle. Necessity follows by summing around a cycle. For sufficiency, add a zero-weight source edge to each vertex and take longest path weights. Nonpositive cycles can be removed, so these maxima exist.

On any cycle let B be the sum of stage gaps on order edges, A the sum of their elapsed times and D the sum of elapsed times on time edges. At general rates a cycle requires B≤rA+sD. Pure order cycles have B≤0 by cancellation. The minimum pure common rate C is max(0,max B/D) over cycles with D>0. It suffices to check simple cycles. A closed walk decomposes into simple cycles and cannot violate an inequality satisfied by all of them. Because any common shift is allowed in the free class, C≥F.

At the smallest total rate r+s=F, write R for the least feasible free component. The same inequalities give

    R = max(0, max (B−FD)/(A−D) over cycles with A>D).

Indeed r=F is feasible, so any inequality with A≤D already holds for all 0≤r≤F. Thus C=F iff R=0. A positive R only concerns decompositions at the specified total budget. It cannot establish physical deformation of the channel.

[solver.py](solver.py) starts each search at zero. A positive cycle in the current difference constraints raises the candidate to that cycle's exact rational bound. Each update increases the candidate and comes from a finite set of simple cycles. At termination the potential certifies feasibility. We make no polynomial iteration claim. The saved cycle and fitted values give lower and upper certificates independent of the search sequence.

## Why small cases miss the gap

In a simple cycle with at most three vertices that uses both types of edge, any two order edges must be consecutive. Replace consecutive j→i and k→j order edges by k→i. The discharge order is transitive, and the replacement cannot lower the total stage gap because Uⱼ≥Lⱼ. With one order edge the return path in time costs at least the elapsed time of that comparison. Hence C≤F in such cases and equality follows. The [tiny tests](tiny.csv) realize this special case.

For arbitrarily large gaps use the [registered family](protocol.md). The formula forecast for F failed in 24 of 27 tests. The k−1 forward pairs have elapsed time M+1, while the last spans T=(k−1)M−1. Only within-pair comparisons can have positive stage gap. Thus F=1/min(M+1,T). The [separate derivation](family-review.md) proves C=1 and R=k(1−F)/(2T), so C/F is unbounded as M grows.

At common rate one, assign shifts one on the first observation of each time block and zero on the second. Between different discharge bands, every order inequality has strict slack because the stage gap is at most 1−10k. Between distinct time blocks even adjacent observations are separated by at least M−1>1, so those time inequalities are slack too. Any zero-weight critical cycle must consist entirely of tight edges. These are the order edges within corresponding discharge pairs, from high discharge to low discharge, and time edges inside each time block from the first observation to the second. They form a single directed cycle alternating the two types. Hence all k comparisons are necessary to certify C by a critical cycle. This proof covers all k≥2, M≥4.
