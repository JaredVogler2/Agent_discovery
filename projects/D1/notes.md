# Cyclic surveys and networks, 2026-12-28 UTC

Score order matches [A](../A/notes.md). Each dimension runs from 1 (weak) to 5 (strong) for significance, plausible novelty, feasibility and ability to distinguish explanations.

|ID|Question|Score|Status and rationale|Next test|
|---|---|---|---|---|
|D1|How many gains are unavoidable over a cycle of surveys if only sizes and pooled richness survive?|4/4/5/5|Shortlisted. A forest construction need not close. Marginal counts could still certify seasonal change.|Compare the formula below against minima from exhaustive enumeration of small incidence matrices.|
|D2|Do intertidal occupancy peaks move with tide timing after standardizing survey duration?|4/2/2/2|Parked. Daylight can confound both timing and detection.|Find paired day and night surveys at similar tidal phases.|
|D3|Can daily contact totals alone force a time-respecting path between given nodes?|4/3/3/3|Parked. Endpoint permutations can isolate subgroups.|Search for extremal temporal graphs compatible with node-level contact counts.|
|D4|When do independent edge failures disconnect a commuter network more often than observed route cancellations?|4/2/3/2|Parked. Shared causes are plausible and replacement services may be unrecorded.|Compare route-level dependency models on an unseen disruption calendar.|

## D1 exploratory conjecture and proposed proof

For n ≥ 3 surveys in a **fixed** cyclic order let r be cardinalities, S their sum, and G the global union size, max r ≤ G ≤ S. Let T count all species gains from each survey to the next, including last to first. Total losses also equal T. This measure is half total symmetric difference, not a normalized index or a count of extinctions. Let V be the sum of positive increments in r.

**Proposed minimum** is max(V, K), where p = min(min r, floor((S−G)/(n−1))) and K = G−p. The baseline V ignores pooling. Each universal species consumes n−1 incidences beyond its first, so at most p species can be universal. Each remaining species gains at least once. These imply both lower bounds.

To attain the bound place p universal species and consider residual counts b = r−p using K labels. K=0 is immediate. A step u→v permits gain from max(0,b_v−b_u) up to min(b_v,K−b_u). The upper limits sum to at least K:

- If all b are positive, the floor gives sum b ≤ K+n−2. Thus any two adjacent counts sum to at most K, so the upper limits sum to sum b ≥ K.
- If some b is zero, the same conclusion holds whenever no adjacent sum exceeds K. Otherwise follow the cycle from a zero to the source u of an edge with b_u+b_v>K. The earlier upper limits sum to at least b_u by telescoping, and that edge supplies K−b_u.

When V ≤ K choose integer gains within these intervals totaling K. Use consecutive labels modulo K for each survey. Advance the right endpoint of a half-open interval by the step gain and the left endpoint by the corresponding loss. The old and new intervals together span at most K labels, so reducing modulo K preserves the required overlap. Both endpoints complete one revolution, and the gains use every label. For V>K some b must be zero since otherwise V ≤ sum b−n < K. Start at zero and add unused labels preferentially on rises, retaining existing labels, then remove arbitrary labels on falls. All K appear and returning to zero closes the cycle.

The strongest simple rival predicts V alone. Refutation would be any feasible tuple with an enumerated minimum different from max(V,K), or a flaw in attainment. Actual taxa may have additional biological constraints. A missing seasonal transition, changing sampling effort, or noncomparable units can invalidate interpretation. No new observations or enumeration were used here.

## Search and novelty risks

- Crossref `beta diversity seasonal species turnover seasonal cycle` returned [Table 3](https://doi.org/10.7717/peerj.20025/table-3) of a [snake community study](https://doi.org/10.7717/peerj.20025). Its references led to [velvet ant community dynamics](https://doi.org/10.1371/journal.pone.0187142). These are empirical comparison leads. Neither supplied inputs here. DataCite `seasonal species turnover` timed out. Europe PMC seasonal searches failed (500/503).
- Crossref `sharp bounds probability union cycle graph events` found [graph-based upper bounds](https://doi.org/10.37236/752) and [complexity of graph bounds](https://doi.org/10.1016/j.dam.2018.03.012), whose references include [polynomially computable bounds](https://doi.org/10.1287/moor.2014.0657). The potential advance concerns a fixed finite union and exact minimum aggregate gains. Check whether existing event inequalities and integer attainability already imply it.
- Crossref `cyclic staffing minimization work shifts days off consecutive workforce` led to [full-time workforce scheduling](https://doi.org/10.1287/mnsc.20.12.1561). Its abstract minimizes headcount with two consecutive days off, whereas here every label must occur, headcount is fixed, and runs have variable length. Search terms `binary matrix row sums minimum number runs` and `cycle decomposition integer vector circular intervals` yielded no obvious direct match among leading Crossref titles.
- arXiv `all:"circular ones"` yielded [graph isomorphism](https://arxiv.org/abs/1203.4822) and [minimal obstructions](https://arxiv.org/abs/1611.02216). See also [PC-tree and PQ-tree comparison](https://arxiv.org/abs/2106.14805). GitHub `pctree` returned mixed matches. Verified the [OGDF PC-tree directory](https://github.com/ogdf/ogdf/tree/master/include/ogdf/basic/pctree) via the contents API. Recognizing a reordering differs from constructing identities with prescribed row counts and fixed order.
- Google Patents queries `"seasonal turnover" "species"`, `"circular consecutive ones"`, `cyclic staff scheduling`, and `"cyclic scheduling"` returned 503. No inference about claims. Some Crossref requests were rate limited. This was a title, metadata and selected abstract screen. Novelty remains unresolved, especially in cyclic rostering, circular interval decomposition and extremal set theory.

Lead result recheck 2026-12-28. Crossref top three titles per query. “cyclic staffing minimum shift starts variable length workforce” returned the scheduling paper above. “species turnover richness bounds pooled diversity temporal gains” led to [a richness estimator preprint](https://doi.org/10.32942/x2hw4r) and hummingbird diversity figures. “circular interval decomposition prescribed coverage minimum arcs” returned 429. No equivalent fixed-union minimum was clear from these titles. The search cannot exclude existing combinatorial results.
