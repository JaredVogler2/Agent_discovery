# L2 independent assessment

I used only the protocol, tile manifest and four height arrays before writing this assessment. The main conjecture survives. The specified 2 by 3 prescribed-path stress test gives no witness. A different grid gives one.

## Argument including flats

Let L and U be the tightened endpoint functions. The triangle inequality along any cap edge gives both functions the cap property, even with zero caps. Work within connected components and assume L ≤ U everywhere. Any feasible surface lies between them. The relaxed label R at each vertex is the maximum attainable endpoint along a walk ignoring upper slope caps after tightening, with unreachable vertices marked absent. Repeated vertices can be excised because every drop is nonnegative, so finite simple walks suffice. For each actual reachable height, its true walk gives at least that label by induction. This checks the upper bound on all feasible realizations, even if the relaxed walk is itself infeasible.

Set H equal to R where present, otherwise L. If H(x) exceeds H(y)+C on some edge, x must have a label because L satisfies caps. Both U(y) and R(x)−D are at least H(x)−C, strictly above H(y) ≥ L(y). This forces a larger label at y, impossible. Thus H obeys all caps.

To avoid a circular predecessor argument on flat cycles, consider labeled vertices unreachable on H. If any exist choose one of maximum label m. Take a relaxed path attaining that label and the first vertex v of that path unreachable on H. It cannot be a source. Its path height is at least m by downhill travel, and R(v) dominates that height. By maximality the three coincide. Its predecessor is reachable on H and has height at least its path value, so the incoming traversal to v works on H too. Contradiction. The unlabeled vertices cannot be reached on H by the upper bound. This gives simultaneous attainment without a steepest-descent assumption. It makes no claim about a specific prescribed path or a greatest surface off the reachable set.

## Counterexample outside the specified tiny path test

Use row-major 3 by 3 indexing 0 to 8, C=1 and D=0 throughout, intervals [0,2] except vertex 1 fixed at 2 and vertex 7 at 0. All other heights at 1 give a feasible surface. Along 0,1,2,5,8,7,6,3 use heights 2,2,2,1,0,0,0,0. These fit all tightened intervals and path steps. Any downhill realization must force 0 to 2 and 3 to 0, contradicting the omitted edge 0–3. This is a reviewer-derived extension. A smaller graph without grid restrictions is a triangle with C=D=1 and all intervals [0,2]. A two-step prescribed route is defeated by its closing edge.

## Reproduction

Run `python -B independent.py` with Python 3.12 and NumPy 2.3.5. This enumerates all cap-valid integer surfaces, derives tight endpoints directly from those meeting the intervals and computes actual reachability via Boolean transitive closure. It checks the two relaxation methods via synchronous passes, including reconstruction and full reachable sets. Counts below measure source-set cases with at least one overstatement. The height comparison uses −1 for absence.

|Grid|Feasible interval inputs|Infeasible|Naive union|Naive heights including absence|Tight mismatch|
|---|---:|---:|---:|---:|---:|
|2 × 3, D=0|33202|13454|16088|54212|0|
|2 × 3, D=1|33202|13454|46728|55252|0|
|3 × 3, varying|4913|14770|20628|36615|0|

All 12 raster scenario checks passed on decompressed arrays matching the listed hashes. I used parallel four-direction array relaxation to convergence. At caps 3, 10, 30 m, feasible blocks at ±3 m were 190, 230, 255 and at ±10 m were 213, 240, 256. The recorded surfaces met caps on 146, 209, 255 blocks respectively. For C=3, ±10 m and D=1, independent intervals counted 152887 reachable cells and tightened intervals 152083 over feasible blocks, differing in 34 blocks. Counts agreed at C=30 for all four variants. The script prints all scenario totals. I did not independently download or decode the PNGs. Block boundaries can remove real constraints and shortcut routes. No inference about ground truth flow or a realistic elevation-error distribution follows.
