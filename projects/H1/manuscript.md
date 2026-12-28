# How shared passenger release times change the minimum number of missed departures

Research note, 28 December 2026. Authorship and priority remain open.

## Abstract

An aggregate boarding table can appear consistent with every passenger catching the first available train if transfer times can vary independently. A gate opening shared by an entire inbound group can invalidate that interpretation. With d departures and largest group size M, we show that shared readiness increases the minimum possible number of passengers boarding late by at most floor(d/2)(M−1) when boarding priority is unrestricted, and at most (d−1)(M−1) when earlier arrivals board first. Both bounds are attained even when each group has just two consecutive possible release times. A constructive rounding argument bounds the error at each departure by the size of a group whose uncertainty spans that departure. Exhaustive tests on 225,279 synthetic instances and an independent assignment calculation support the results. The analysis concerns a fixed transfer pool, without attributing a cause to delayed boarding.

## 1. Question and scope

Transit researchers use automated records to infer passengers left behind [1] and individual trajectories to estimate transfer delay [2]. We study what can be certified when the transfer pool is known but identities are missing. For example, an inbound shuttle may discharge passengers through a common gate. Whether the gate opens before or after an outbound train leaves can move a whole group across the same departure boundary.

Individual opportunities with consecutive eligible indices suggest convex bipartite matching [3]. The shared-release constraint instead resembles rounding a split demand to one choice. General single-source unsplittable flow admits additive congestion bounds in terms of largest demand [4,5]. Our rounding must preserve a lower bound on every readiness prefix while controlling excess locally. The proposed contribution is to convert this one-sided control to sharp bounds on two distinct boarding objectives. The elementary individual matching problem and additive-demand principle are prior ideas.

## 2. Model and objective

Write Bⱼ for the number of passengers from a fixed pool observed boarding train j, j=1,…,d. Group i has nᵢ≥1 passengers whose possible first boardable train lies in [lᵢ,uᵢ]. A first boardable train is defined by physical readiness before departure, independently of available space. All subsequent trains are allowed. Each passenger boards once, by d. All counts are integers with ∑Bⱼ=∑nᵢ. A miss counts a passenger once if they board strictly after the first opportunity. This definition excludes any inference about deliberate waiting, crowding or missed timetable promises.

In the **individual** model each passenger chooses a feasible readiness index. In the **shared** model every passenger of a group has the same readiness index. A group need not board together. Under **free priority**, any eligible passenger can take an observed boarding position. Under **FIFO**, previously waiting passengers board before newly ready passengers. Ties do not affect the count.

For fixed numbers Rⱼ becoming ready and Qⱼ=∑ₕ≤ⱼ(Rₕ−Bₕ), set Q₀=0. A feasible assignment exists exactly when all Qⱼ≥0 and Q_d=0. Necessity follows from the prefix counts, and boarding the earliest eligible passengers fills every slot under these inequalities. The minima for fixed R are

    free(R) = ∑ⱼ max(0,Rⱼ−Bⱼ)
    FIFO(R) = ∑ⱼ min(Bⱼ,Qⱼ₋₁).

For free priority, serve as many newly ready passengers as possible at each departure. The per-departure limit min(Rⱼ,Bⱼ) on immediate boardings is attained because the backlog covers any shortfall. Under FIFO each earlier waiting passenger boarding at j is already late. The second formula counts exactly those boardings.

## 3. Local rounding lemma

Let Fⱼ denote cumulative readiness in any individual solution. For boundary j between departures j and j+1, put

    wⱼ = max({0} ∪ {nᵢ−1 : lᵢ≤j<uᵢ}).

**Lemma.** There exists a shared assignment with cumulative readiness Sⱼ satisfying 0≤Eⱼ=Sⱼ−Fⱼ≤wⱼ for 1≤j<d, with E₀=E_d=0.

**Proof.** Process trains in order. First release every remaining group whose last possible index is now. Then, while cumulative shared readiness falls short of the target Fⱼ, release an available group of earliest last index, breaking ties arbitrarily. There are enough available passengers because the target comes from an individual profile with the same earliest indices. No deadline is missed.

Fix j. If all groups chosen through j have deadlines at most j, their entire mass is already in Fⱼ, so the excess is zero. Otherwise consider the last group i chosen through j whose deadline exceeds j. At its selection time s≤j it was optional. Cumulative readiness was below Fₛ just before it was selected, so the excess immediately afterward is at most nᵢ−1. Every later selection through j has deadline at most j and earliest index strictly greater than s. Indeed if such a group had been available at s it would have taken priority over i. Consequently their total size is at most Fⱼ−Fₛ. This gives Eⱼ≤nᵢ−1≤wⱼ. By the last departure all passengers have been released.

The lemma ensures that the two models agree on feasibility. The same fact follows by releasing all groups as early as possible. The local upper bound is what controls the objectives.

## 4. Sharp bounds

**Theorem.** Let Δ denote the shared minimum minus the individual minimum under a fixed queue rule in a feasible instance. With M=maxᵢ nᵢ,

    0 ≤ Δ_free ≤ max over nonconsecutive J ⊆ {1,…,d−1} of ∑ⱼ∈J wⱼ ≤ floor(d/2)(M−1),
    0 ≤ Δ_FIFO ≤ ∑ⱼ wⱼ ≤ (d−1)(M−1).

**Proof.** The shared model restricts choices. Round a minimizing individual profile for the rule in question by the lemma. For FIFO the increase in every backlog is Eⱼ and taking a minimum with fixed Bⱼ₊₁ increases a term by at most Eⱼ. For free priority, the change in newly ready counts at j is Eⱼ−Eⱼ₋₁. Taking a positive part increases the objective by at most the sum of the positive increments of E. Split those increments into maximal consecutive runs. Each run contributes at most its terminal excess. These terminal indices are nonconsecutive and lie before d because E_d=0. Summing the corresponding local bounds proves the result. The maximum weight of nonconsecutive boundaries is computed by comparing the best value through j−1 with wⱼ plus the best value through j−2, initializing missing values to zero.

**Sharpness.** For free priority use one group of M on each disjoint pair of successive trains (1,2), (3,4), and so on. Each pair boards (1,M−1). Leave an unmatched final train empty. In the individual model everyone can board immediately. In the shared model each pair needs its entire group ready at its first train because earlier groups are exhausted. Thus each pair contributes M−1 misses.

For FIFO place one size-M group on every consecutive pair [i,i+1], i=1,…,d−1. Board (1,M,…,M,M−1), with d−2 middle trains. Each individual model again admits the immediate assignment, one rider early and the rest late within each window, all boarding upon readiness. Through train j<d the boarding total is 1+(j−1)M, exceeding the combined size of all earlier groups. Group j must therefore be released at j. The backlog after every nonfinal train is M−1. FIFO counts M−1 delayed boardings on each following train. Free priority here counts only M−1 in total. Both constructions also saturate the respective local inequalities.

![Two exact examples of forced group release](figure.svg)

**Figure 1.** Six trains, groups of four. The same individual feasibility conclusion of zero misses can coexist with nine mandatory misses in the first shared model or fifteen under FIFO in the second.

**Computational scope.** As a separate analytical consequence, deciding whether zero shared misses are attainable is strongly NP-complete even with a common full interval. In the classical 3-PARTITION problem [6], take 3d positive items of total dB strictly between B/4 and B/2. Make each item a group of its size with full eligibility and request B boardings on each train. Zero misses under either rule require assigning entire groups to trains summing to B on each. Each train must receive exactly three groups, so this is exactly a three-partition. The assigned indices give a polynomially verifiable certificate. Thus rounding gives a guarantee relative to an individual optimum without providing a general exact optimizer for shared assignments.

## 5. Verification

We registered [the finite design](protocol.md) at commit 4fd6f2d. The main sweep used two to four departures and up to three groups of sizes one through three, total size at most six. Each distinct multiset of interval-size tuples was crossed with every possible boarding vector of the correct total. We enumerated individual allocations and shared choices and checked 13,667 distinct readiness and boarding pairs by enumerating boarding orders. The cumulative construction passed all 52,098 group-specific profile checks.

|Synthetic design quantity|Count|
|---|---:|
|All instances|225,279|
|Feasible under either and both models|131,813|
|Strict increase in free minimum|30,756|
|Strict increase in FIFO minimum|37,524|
|Different shared minima between queue rules|30,460|
|Strict improvement from local free bound among feasible cases|96,030|

Maximum observed gaps in the small sweep are shown as free / FIFO pairs. The cap of six passengers prevents the full overlapping construction at d=4, M=3.

|Departures|M=1|M=2|M=3|
|---|---:|---:|---:|
|2|0 / 0|1 / 1|2 / 2|
|3|0 / 0|1 / 2|2 / 4|
|4|0 / 0|2 / 3|4 / 5|

All 36 separate sharpness examples for d=2…7 and M=2…4 met their theoretical targets. A [separate reviewer](review.md) independently checked every archived instance using a recursive assignment calculation and examined the proof. No discrepancy appeared. These are counts of deliberately enumerated designs. They estimate neither transport frequencies nor uncertainty about any actual network.

## 6. Limits and next test

Under a common physical gate, the individual relaxation can understate unavoidable delayed boarding by an amount proportional to group size and timetable length. Which ceiling applies depends on priority. An independent walker model, a common platform release and a rule that requires boarding as a group describe different processes. In particular the theorem permits splitting a cohort across boardings after its common release. Abandonment, supplemental passengers, upper waiting limits or route-specific eligibility can break the prefix criterion. Public station-level hourly counts do not isolate this closed transfer pool. A practical next test would require independent gate and per-departure counts for a known shuttle transfer, with the boarding policy recorded before comparison.

## References

1. Y. Zhu, H. N. Koutsopoulos and N. H. M. Wilson. [Inferring left behind passengers in congested metro systems from automated data](https://doi.org/10.1016/j.trc.2017.10.002).
2. [Day-to-day and seasonal regularity of network passenger delay for metro networks](https://arxiv.org/abs/2107.14094v1).
3. F. Glover. [Maximum matching in a convex bipartite graph](https://doi.org/10.1002/nav.3800140304).
4. Y. Dinitz, N. Garg and M. X. Goemans. [On the single-source unsplittable flow problem](https://doi.org/10.1007/s004930050043).
5. C. Swamy et al. [Unsplittable Cost Flows from Unweighted Error-Bounded Variants](https://arxiv.org/abs/2510.21287v1), Theorem 1.1.
6. M. R. Garey and D. S. Johnson. [Complexity results for multiprocessor scheduling under resource constraints](https://doi.org/10.1137/0204035).

## Editorial status

A methods note may suit *Operations Research Letters* or *Discrete Applied Mathematics*, conditional on stronger novelty review in interval scheduling and rounding. The computational reduction and per-profile formulas are immediate applications of familiar arguments. Priority of the local scheduling lemma and sharp paired bounds remains unresolved. [Search log](sources.md) and [reproduction instructions](README.md). No submission has been made.
