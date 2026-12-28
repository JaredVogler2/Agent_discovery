# Which repeat-use counts are compatible with daily occupancy totals?

Methods note for evaluation at *Operations Research Letters*. No authorship or submission decision. Synthetic evidence only.

## Abstract

Daily counts of starts and ends leave many possible assignments of stays to users. We characterize every compatible frequency partition under positive integer duration and a common minimum turnaround before reuse. A priority calculation attains all maximal prefix sums at once. A transfer on cumulative start and end paths realizes every integer partition below those prefix sums. This yields a sharp test for the number of users with multiple stays at each proposed distinct-user total. Exhaustive enumeration over six days and up to six stays checked 261,219 combinations of margins and turnaround rules. Treating the oldest pending start as the one discharged first changed the repeat-count test in 15,408 cases indexed additionally by distinct-user total. These synthetic results give no empirical readmission estimates.

## Motivation and prior work

Suppose a unit reports occupied beds and discharges each day. A total of N stays involving P distinct people determines N−P returns after initial stays. How many people accounted for those returns? Without P the all-singleton explanation always remains possible. We therefore ask for the possible counts at each P.

Packing fixed intervals on parallel tracks is classical [1,2]. Chain packing in general partially ordered sets can encounter obstructions to simultaneous optimality [3]. Here only the multisets of starts and ends are fixed. Changing their pairing affects what can be inferred. Shanthikumar and Yao [4] connect priority rules and optimization on every subset to a polymatroid performance region. We use that familiar principle in a direct counting argument. Our key step constructs admissible histories for each integer vector, since convex combinations of histories alone cannot guarantee integer realizations.

## Daily margins

At boundary t=0,…,H let a(t) count starts and d(t) count ends. An interval [s,e) has integer s<e. Ends precede starts at the same time. Occupancy C(t) just after those events satisfies a(t)=C(t)−C(t−1)+d(t), with C(−1)=C(H)=0. Assume nonnegative integer event counts and d(t)≤C(t−1). Totals of starts and ends equal N≥1. Pairing and assignment to identities are free. Following an end at e, an identity can start again only at time ≥e+g with integer g≥0. A pool of N labels suffices. Empty labels are ignored.

Let F(k) be the maximum number of stays belonging to any k labels together, 0≤k≤N. Unselected stays can use separate labels. A partition λ of N is the nonincreasing list of positive stay counts, padded by zeros to N.

## A priority theorem

**Claim.** Exactly the partitions satisfying

    λ₁ + … + λₖ ≤ F(k)    for every k

are possible. To compute F(k), initialize A(t)=D(t)=0 at negative t. Then in time order compute

    D(t) = min(D(t−1) + d(t), A(t−1))
    A(t) = min(A(t−1) + a(t), k + D(t−g))
    F(k) = A(H).

Hence all prefix tests together cost O(HN) arithmetic operations.

**Simultaneous upper bounds.** Use a fixed order of N labels. At each end release the highest priority active labels first. For starts take the highest priority eligible labels. Every unused label is available and N bounds total starts, so there are enough eligible labels. Valid margins give enough active labels for ends. Among the first k labels there are A(t−1)−D(t−1) active before ends and k+D(t−g)−A(t−1) available before starts, with D(t) already computed when g=0. Thus their cumulative counts follow the recurrence. For an arbitrary history and any k labels those counts satisfy the corresponding upper inequalities. Both right sides are monotone, so induction gives simultaneous dominance. All labels finish idle or cooling down, hence D(H)=A(H). Moreover the resulting counts are ordered since an inversion would give a subset beating its prefix. Their vector μ has entries F(k)−F(k−1).

**Integer transfers.** For a single label write X=(A,D) for its cumulative paths. The restrictions are nondecreasing integer coordinates, zero past, equal final totals and

    D(t) ≤ A(t−1),     A(t) ≤ 1 + D(t−g).

These suffice. Ends can only release an active stay, starts can only use a label after any required delay, and increments cannot exceed one. The inequalities between coordinates are preserved by adding a common constant and taking pointwise minima or maxima of two satisfying paths. For example if both inputs obey u≤v+c then min(u₁,u₂)≤min(v₁,v₂)+c, and likewise for maximum.

Take paths X and Y ending at counts x and y with x≥y+2. Set h=x−y−1. Replace them by

    min(X,Y+h),     max(X−h,Y),

where the shift applies to both cumulative coordinates and their past. The transformed paths have zero past, equal start and end totals within each label and final counts x−1 and y+1. The two paths sum to X+Y pointwise. Thus neither daily margin changes. This construction can change the start-end pairing.

To reach λ from μ, take the first index i where the sorted current vector differs from λ. It exceeds λ there by prefix dominance. Take the first later j where it is below λ, which exists by equal sums. The two entries differ by at least two since λ is nonincreasing. Transferring one unit reduces each intervening prefix by one while leaving it at or above its target. Sorting anew cannot lower any prefix sum. The integer sum of squared counts strictly decreases, so the process terminates at λ. Necessity follows from the definition of F.

## Number of repeat users

Let 1≤P≤N. An integer R counts users with at least two stays in some compatible history exactly when

    0 ≤ R ≤ min(P,N−P)    and    F(R) ≥ N−P+R.

Indeed P−R singletons leave M=N−P+R stays for the R repeat users. For sufficiency R=0 forces P=N and is immediate. Otherwise choose an attaining R-label subset and retain any M of its stays, giving every other stay its own fresh identity. Removing whole stays never violates a minimum gap. On the selected labels transfer until counts differ by at most one. Because M≥2R, every selected label now has at least two stays. This gives exactly P labels with positive counts.

Since F has nonincreasing successive differences, F(R)−R is concave on the integer grid. At fixed P the compatible R therefore form an integer interval or the empty set. Computing F once permits scanning for its endpoints. Fixed P can itself be impossible, even when the total N allows that many labels arithmetically.

**Which P are feasible?** Extend every stay on the right by g. The number covering boundary t is the cumulative number of starts through t minus the cumulative number of ends through t−g. This quantity depends only on the margins. Its maximum q is a lower bound on P, and q labels suffice for any fixed pairing. At each start use a label whose extended interval has ended, available by the depth bound. Splitting labels gives every P from q to N.

This also explains why the oldest-start rule is exact for the six-day, gap-two control. No label can fit three stays, which would require at least seven days. Any q-label solution has N−q doubletons and the remaining labels are singletons. Its k largest counts sum to min(2k,k+N−q,N). These three bounds are necessary because no label exceeds two, every unselected stay can be put on a fresh label to meet the depth lower bound, and there are N stays overall. Hence F is independent of pairing in this case and R=N−P for each feasible P.

## Why a stack also computes F

The registered alternative pairs each end to the newest unmatched strictly earlier start. To see optimality, fix ends in chronological order. Suppose an end d uses start a while the desired later start b is paired with a later or tied end e, where a≤b<d≤e. Replace [a,d), [b,e) by [a,e), [b,d). Extend each right endpoint by g for compatibility tests. If both original intervals belonged to a depth-k selection, the replacement preserves its depth profile. If just one belonged, the new inner interval fits inside it. If neither belonged, keep the remaining selection. We can therefore enforce each stack choice without decreasing the best selection size. A depth-k set can always be assigned to k labels by taking any free track at each start.

For fixed extended intervals, scan starts and discard the active interval ending latest whenever depth exceeds k. To prove optimality, maintain an optimum avoiding prior discards. On overflow at least one member of the k+1 active intervals is absent from the optimum. If the latest ending member belongs to it, replace that member by an absent one. From the current time onward the replacement ends no later. Before this time the undropped scanned intervals already respected depth k, and unscanned starts cannot contribute. Thus some optimum avoids the new discard as well. This argument is for extrema. Assigning identities to the stack pairing alone need not realize all the intermediate partitions.

## Exhaustive test

The [protocol](protocol.md) was frozen at c83b5ae before testing. The priority recurrence was an additional proof route identified before outcomes. Enumerate every one-label sequence over six days, then every unordered multiset of these sequences with one through six total stays. Deduplicate triples of start margin, end margin and frequency partition within each gap. A coverage check generates sorted start and end lists and requires each ordered start to precede its corresponding ordered end, a necessary condition by counts and sufficient by direct pairing. Each gap permits the same margins because singleton assignments are always available. Compare every observed partition set to the prefix predictions and test every P from 1 through N, including infeasible P. We also substitute F from the oldest-start pairing and test ignoring turnaround.

| Gap | Margin pairs | Distinct margin and partition records | Feasible P cases | Oldest-start F mismatches | Oldest-start R set mismatches | Ignoring gap R set mismatches |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 87,073 | 290,085 | 233,233 | 10,698 | 12,167 | 0 |
| 1 | 87,073 | 187,733 | 178,990 | 2,814 | 3,241 | 68,269 |
| 2 | 87,073 | 139,491 | 139,491 | 0 | 0 | 101,056 |

Each row evaluates 488,033 margin-P combinations. Against enumeration, the stack and priority calculations agreed with every F, the prefix rule reproduced every partition set, and the repeat test reproduced every R set. [Independent review](review.md) matched all 617,309 distinct records by assigning labels to multisets of intervals. Ignoring the gap changed the R set even among feasible P in 14,026 and 7,314 cases at gaps one and two. The bare arithmetic bound 0≤R≤min(P,N−P) was loose in 146,160, 91,917 and 52,418 feasible cases respectively. This last comparison is weak since it even permits zero when P<N. The counts are exhaustive for the specified finite domain. They have no sampling uncertainty there and supply no frequency estimate for larger systems.

![Illustration of two endpoint pairings](figure.svg)

*Figure 1.* At gap zero the oldest-start pairing prevents any label from taking three stays. Pairing the intermediate end with the newest eligible start allows one person to take three one-day stays alongside one long stay. Both assemblies have two occupied beds on days 3–5 and the same discharge counts. The possible repeat-user counts at P=2 are one and two.

## Limits and interpretation

If stays are linked, some exchanges may be forbidden. Fixed stay lengths, censored boundary episodes, variable recovery delays, incompatible user classes, multiple units and uncertain reporting require separate analysis. No measured patient records, clinical outcomes or hospital rates are represented. The formulas can screen consistency of synthetic reporting examples and clarify what additional linkage information would resolve. [Prior work](sources.md) limits the novelty claim to the specific recurrence, realization argument and application, subject to further review.

## References

1. Arkin & Silverberg. [Scheduling jobs with fixed start and end times](https://doi.org/10.1016/0166-218X(87)90037-0).
2. Faigle, Kern & Nawijn. [A Greedy On-Line Algorithm for the k-Track Assignment Problem](https://doi.org/10.1006/jagm.1998.1001).
3. Chappell. [Polyunsaturated posets and graphs and the Greene–Kleitman theorem](https://doi.org/10.1016/S0012-365X(02)00433-8).
4. Shanthikumar & Yao. [Multiclass Queueing Systems: Polymatroidal Structure and Optimal Scheduling Control](https://doi.org/10.1287/opre.40.3.S293).
