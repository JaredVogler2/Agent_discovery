# One admissible terrain for every possible downhill destination

*Research note for review · 2026-12-28 · potential venue: Computational Geometry: Theory and Applications*

## Abstract

A raster with uncertain heights and bounded adjacent differences describes a family of surfaces. We ask which vertices a specified source set can reach on some surface by following edges with prescribed minimum drops. After tightening the height intervals by graph distance, a descending label search can ignore the difference caps. Its labels and the remaining lower endpoints give one globally admissible surface realizing every possible destination and attaining each destination's greatest reachable height. Exhaustive checks agreed on 513,958 small-grid source queries. Public elevation tiles illustrate that ignoring caps without tightening can overstate reachability even on consistent inputs. For a prescribed route with zero minimum drop, a triangle test characterizes when the chain alone suffices after tightening.

## 1. Question and prior work

A downhill feasibility screen might reject a proposed connection between a source and an outlet if no elevations compatible with the survey and slope assumptions permit it. If each destination is considered separately, mutually incompatible surfaces might appear to be necessary. We show that no such conflict arises under one specific routing rule.

[Driemel, Haverkort, Löffler and Silveira](https://arxiv.org/abs/1111.1651) already proved canonical realizations for potential watersheds under interval uncertainty and graph steepest descent. Their overlay lemma and priority queue are especially relevant. Our rule allows any qualifying descent and couples neighboring uncertain heights by difference caps. Steepest descent depends on competing neighbors, so the models answer different questions. Both canonical realizations and [distance-based Lipschitz extensions](https://doi.org/10.1090/S0002-9904-1934-05978-0) have precedents. The issue here is whether marginally tightening the height intervals eliminates the need to maintain coupled constraints during reachability search.

## 2. Model and simultaneous realization

Let G be a finite simple undirected graph. Each vertex x has a closed bounded real interval [l(x),u(x)]. Each edge xy has a cap C and a drop threshold D with 0 ≤ D ≤ C, possibly different across edges. An admissible height function h satisfies every interval and |h(x)−h(y)| ≤ C. Travel from x to y along this edge is permitted whenever h(x)−h(y) ≥ D. Sources in a nonempty set A are reachable by zero steps. A vertex is possible if reachable from at least one member of A on at least one admissible surface. When D = 0 on flats, travel may go either way.

Let d be shortest-path distance with lengths C, working component by component. Tighten the endpoints to

$$
L(x)=\max_z(l(z)-d(z,x)), \qquad U(x)=\min_z(u(z)+d(z,x)).
$$

Every admissible h satisfies L ≤ h ≤ U by telescoping along paths. Both envelopes satisfy the edge caps by the triangle inequality, so L ≤ U everywhere suffices for feasibility and each envelope is itself admissible. Reject inconsistent inputs first.

On the tightened intervals initialize b(x) = U(x) for sources and leave all other vertices unlabeled. Process labeled vertices from greatest to least current label, finalizing each once. From x offer y the value

$$
q=\min(U(y),b(x)-D_{xy}).
$$

Accept q if at least L(y) and y has no label or a strictly smaller label. Record the offering predecessor whenever a label improves.

**Theorem 1.** Labeled vertices are exactly the possible vertices. Set h(x) = b(x) there and h(x) = L(x) elsewhere. This single admissible surface attains the greatest reachable height at every possible vertex.

**Proof.** Every offer is at most its originating label. Consequently the processed labels never increase, a finalized vertex cannot subsequently improve, and on termination every allowed offer from a labeled vertex is dominated by the recipient's label. Along any path admissible on another surface f, induction gives b(x) ≥ f(x) starting at its source. Indeed the next offer is at least the next height on f. Thus the search misses no possible destination and its labels bound all reachable heights from above.

It remains to check the witness itself. It lies in [L,U]. For any oriented edge xy we show h(y) ≥ h(x)−C. If x is unlabeled this follows from h(y) ≥ L(y) ≥ L(x)−C. Otherwise U(y) ≥ U(x)−C ≥ b(x)−C. Also b(x)−D ≥ b(x)−C, so the offer q is at least b(x)−C. Either L(y) exceeds q or y has label at least q. In either case the claimed inequality holds. Applying it in both directions gives the cap. Finally, a labeled nonsource has a last offering predecessor processed earlier, with height at least its label plus the required drop. Following these predecessors back reaches a source even under ties. Each label is therefore realized by an admissible path on h. ∎

The envelopes take two multi-source shortest-path searches, one after negating heights. Initial priorities may be shifted by a common constant if needed. The last search is another priority queue traversal, taking O((|V|+|E|) log(2+|V|)) total time and linear storage with a binary heap on simple graphs. Negating heights and exchanging interval ends converts a query for all possible origins draining to any outlet in A into this same problem. Multiple sources here mean a union. The theorem does not assert simultaneous realization of the individual reachability relation for every source separately.

## 3. A prescribed route

The [initial](protocol.md) test found no obstruction on its chosen 2 × 3 route. The theory below was developed **after** seeing that outcome. The [follow-up](path-plan.md) fixed a wider enumeration before the new checks.

Consider a simple route p₀,…,pₖ in a connected graph with D = 0. A local test first checks the original box for global consistency. It then asks only for a nonincreasing sequence in the tightened intervals along this route, with drops no larger than each traversed cap. The global test requires one admissible terrain supporting this same sequence of vertices, allowing the heights to be chosen afresh. Define P(i,j) to be zero for i ≤ j and the sum of route caps from j to i otherwise. Put

$$
E(x,y)=\min\{d(x,y),\min_{i,j}(d(x,p_i)+P(i,j)+d(p_j,y))\}.
$$

**Theorem 2.** For this route the local and global tests agree for every initial interval family exactly when E satisfies every directed triangle inequality.

**Proof.** Regard an arc x→y of cost c as the constraint h(y) ≤ h(x)+c. For any graph of nonnegative costs with directed shortest distances r, intervals [l,u] are feasible exactly when l(y) ≤ u(x)+r(x,y) for all x,y. Necessity follows along paths. For sufficiency take h(y) = min over x of u(x)+r(x,y), which satisfies the bounds and arc constraints by the triangle inequality. This is the familiar [difference-constraint network](https://doi.org/10.1016/0004-3702(91)90006-6) argument.

The chain alone has distances P. Local feasibility thus requires original consistency and L(pⱼ) ≤ U(pᵢ)+P(i,j) for all i,j. Expanding the envelopes gives exactly l(y) ≤ u(x)+E(x,y) for all x,y. Global feasibility adds zero-cost forward route arcs to the original bidirectional cap graph. Its distances R are the shortest-path closure of E. Indeed every E entry comes from an allowed walk, while E never exceeds the cost of any corresponding single arc. Thus equality of tests follows when E is already closed under triangles.

Conversely any strict triangle defect gives x,y with R(x,y) < E(x,y). Choose R(x,y) < t ≤ E(x,y). Fix x at 0 and y at t, leaving all other intervals [0,t]. The sole positive difference between a lower and an upper endpoint is t for this ordered pair, so the local test passes and the global test fails. This proves necessity and supplies a two-anchor obstruction. ∎

For unit caps these distances are integers, hence an integer t ≤ d(x,y) always suffices. The closure step itself is standard. The route-specific interpretation is that one forward excursion may miss a constraint imposed by linking several excursions through off-route edges.

![An admissible surface and a prescribed route that fails an off-route cap](figure.svg)

*Figure 1. Registered follow-up example.* On the row-major 3 × 3 grid fix vertex 1 at 2 and vertex 6 at 0. All other intervals are [0,2], C = 1 and D = 0. The right-hand heights satisfy the tightened intervals and step bounds on 0,1,2,5,8,7,6,3. Every nonincreasing assignment there forces vertex 0 to 2 and vertex 3 to 0, contradicting their connecting edge. Enumeration found 80 admissible integer surfaces and none supporting this prescribed route. The left panel allows direct travel 0→3, so the obstruction is specific to the route.

## 4. Verification

### Exhaustive surfaces

We enumerated integer surfaces for every [specified box](protocol.md). For integer bounds, flooring any admissible real surface preserves every weak integer difference inequality, including required drops. For maximum attainable heights on a given path, rounding **up** likewise preserves all constraints and can only increase the target height. Consequently the enumeration captures the true extrema. Ground truth used graph traversal for each compatible surface. We compared reachable sets, endpoint maxima and feasibility of the reconstructed witness. A baseline repeated the search with raw intervals and no caps.

| Grid and drops | Feasible boxes / tested | Source-set queries | Raw search overstated set | Tight search discrepancies |
|---|---:|---:|---:|---:|
| 2 × 3, zero | 33,202 / 46,656 | 232,414 | 16,088 | 0 |
| 2 × 3, one | 33,202 / 46,656 | 232,414 | 46,728 | 0 |
| 3 × 3, varying | 4,913 / 19,683 | 49,130 | 20,628 | 0 |

Each feasible box used every singleton source and the opposite-corner pair. Cases reuse terrains. [Independent verification](review.md) used Boolean transitive closure, direct extrema over feasible surfaces and synchronous relaxation. Its counts agree. The initial prescribed-route prediction **failed**. Exactly 10,830 boxes passed the tightened local test on 0,1,2,5,4,3 at zero drop, and every one extended globally.

### Follow-up classification

We enumerated every oriented simple route with at least one edge on the two grids. For each, we tested every ordered anchor pair and integer t from 1 to the anchors' graph distance. Chain-level propagation checked local feasibility and directed cost balls checked global feasibility. Of 98 routes on the 2 × 3 grid, eight had triangle defects. All eight used five edges. One was 0,3,4,5,2,1 with vertex 2 at 0 and vertex 3 at 2. The original five-edge route had no defect. Of 644 routes on the 3 × 3 grid, 216 had defects. On both grids the [classification](paths.csv) agreed with the two-anchor probes for every route. This comparison tests the closure calculation, and only the example in Figure 1 and the original prescribed-route test received separate exhaustive surface checks.

### Public elevation scenarios

We used four adjacent [AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) covering part of San Francisco Bay, partitioned into 256 disjoint 32 × 32 blocks. Each block used its pixel (16,16) as source, four-neighbor edges and no boundary links. All values were processed in units of 1/256 m. The illustration includes bathymetry. In a descriptive check, 142 blocks had no positive recorded height. The comparison therefore evaluates a computational method on raster data and cannot be interpreted as a terrestrial runoff survey.

| Tolerance (m) | Edge cap (m) | Valid blocks | Blocks overstated, D=0 | Blocks overstated, D=1 m |
|---|---:|---:|---:|---:|
| ±3 | 3 | 190 | 16 | 10 |
| ±3 | 10 | 230 | 10 | 6 |
| ±3 | 30 | 255 | 0 | 0 |
| ±10 | 3 | 213 | 11 | 34 |
| ±10 | 10 | 240 | 13 | 13 |
| ±10 | 30 | 256 | 0 | 0 |

At ±10 m, cap 3 m and drop 1 m, the raw search returned 152,887 reachable cells in valid blocks versus 152,083 after tightening. Every reconstructed surface passed its interval, cap and reachability checks. At caps of 3, 10 and 30 m the recorded surfaces themselves met the constraints in 146, 209 and 255 blocks. Their reached sets were always contained in the corresponding possible sets. [All comparisons](raster.txt) include reference totals on common support. Differences at large caps were negligible for these blocks and no general ranking of the scenarios follows.

## 5. Limits and implications

Theorem 1 relies on being able to travel in either direction along every cap edge if the drop suffices. Physical obstacles, prescribed outlets with extra boundary constraints, competing gradients, correlated errors beyond pairwise caps and hydrologic dynamics require separate models. A possible destination need not be reachable on every terrain. Flat edges are especially permissive. The block boundaries omit surrounding constraints as well as alternative paths. The chosen caps, tolerances and drop thresholds are sensitivity settings without calibration to measurement errors. Neither drainage probabilities nor real water movements were measured.

For this model the useful distinction is between screening possible destinations and validating a particular route. The former needs three graph searches and one surface witness. The latter may require global consistency even after every interval has been tightened. A negative answer from a correctly specified possible-destination screen rules out every admissible route, while a positive answer for a prescribed chain requires checking the omitted edges or proving the triangle condition.

[Reproduction and citations](README.md) · [Prior work and access limits](sources.md). Terrain from Mapzen, United States 3DEP and global GMTED2010 and SRTM courtesy of USGS, global ETOPO1 from NOAA.
