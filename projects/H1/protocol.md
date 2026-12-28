# H1 • Aggregate rail transfers with shared readiness uncertainty

2026-12-28 UTC. Algebraic exploration and initial transport and matching search only. No instance enumeration yet. The simple individual matching problem overlaps classical convex bipartite matching. The sharper question concerns loss from a shared gate opening under two queue rules.

## Model

On d ordered departures, Bⱼ passengers in the studied transfer pool board departure j. Each of g inbound cohorts has nᵢ≥1 members. Their possible first boardable departures are an inclusive interval [lᵢ,uᵢ] (a shared gate or group release). All passengers board exactly once by d, possibly later than their first opportunity, with no upper wait restriction. The two models permit either individual first choices in that interval, or one shared first choice per cohort. No causal assertion about why someone boards later. A miss counts a passenger once if their actual boarding index strictly exceeds their first boardable index.

For a ready-count profile R, let Qⱼ be cumulative R minus cumulative B through j. Predict that a profile is feasible precisely when Q≥0 and Q_d=0. If priority is unrestricted the minimum misses at fixed R are sum max(0,Rⱼ−Bⱼ). For earliest-ready-first (FIFO, ties arbitrary), predict sum min(Bⱼ,Q_{j−1}) with Q₀=0.

## Candidate results

With M=max nᵢ and B summing to cohort size, predict the two models agree in feasibility. For each queue rule compare minimum misses over all shared choices to the corresponding individual optimum. The shared minus individual gap is nonnegative and at most

- floor(d/2)(M−1) with unrestricted priority,
- (d−1)(M−1) under FIFO.

Both bounds should be attainable. For an individual feasible profile, predict a shared choice whose cumulative readiness exceeds the corresponding individual totals by between 0 and M−1 at every boundary. Proposed rule is to take all remaining deadline cohorts at each departure, then available cohorts in earliest deadline order until the cumulative target is reached. Break ties by cohort index. Also predict the stronger local bound at j of max(0, nᵢ−1 over cohorts with lᵢ≤j<uᵢ). The unrestricted gap should then be bounded by the maximum sum of these local bounds over nonconsecutive boundaries. Test that it sometimes strictly improves the uniform bound. A rival assumes the individual answer certifies the full minimum.

## Prospective finite checks

- Enumerate d=2..4 and g=1..3, each nᵢ=1..3 and all intervals. Remove permutations of cohorts by sorting (l,u,n) tuples, and require total passengers ≤6. Enumerate every weak composition B of that total. For every instance record infeasibility or four minima. Compute all ready profiles via individual count allocations and shared choices, then apply the proposed cost formulas. Test the proposed cumulative construction, local bound and covering intervals on every distinct individual profile, including those without any shared representation at exactly the same counts.
- Independently enumerate feasible boarding patterns for each distinct (R,B) in the grid using literal boarding sequences without the cost formulas. Check both optimum formulas, exact feasibility, every proposed bound and all totals. Any discrepancy fails that component. Include singleton, fixed-window, empty departure and infeasible controls. Archive witness inputs and computed minima. Report maxima by d,M, counts of strict discrepancies and cases where the unrestricted local bound improves on the uniform bound.
- Require a strict model gap under each queue rule and at least one case where the shared optimum depends on the queue rule. Check equality families separately for d=2..7 and M=2..4. For unrestricted priority use floor(d/2) size-M cohorts on disjoint successive two-departure windows, B=(1,M−1) on each and any final singleton departure empty. For FIFO use d−1 size-M cohorts on consecutive overlapping pairs [i,i+1], B=(1,M,…,M,M−1) with d−2 middle entries. Each family should admit zero individual misses and the predicted shared gap. Exhaust shared choices, verify the zero-miss profile by construction. A missed equality fails the corresponding sharpness prediction.
- No records of real passengers. Counts concern deterministic synthetic instances only. No seeds, estimated incidence, p-values or extrapolation to unrestricted rail operation. Compare against prior work on matching, packet scheduling, unsplittable flow, rounding and batch assignment before recommending a manuscript.
