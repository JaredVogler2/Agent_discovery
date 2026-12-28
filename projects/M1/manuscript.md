# Unavoidable downhill destinations on graphs with uncertain heights

*Research draft · 2026-12-28 · possible venue: Discrete Applied Mathematics*

## Abstract

Under interval uncertainty in vertex heights and a common bound on adjacent differences, a downhill path to a target can exist on every surface even when each individual path fails on some surface. Moreover, destinations avoidable separately need not be avoidable together. We give small rectangular examples of both phenomena. A connected graph guarantees a simultaneous minimum reachable set for every consistent interval assignment and every nonempty source set if and only if its diameter is at most two. In this class it equals reachability along always-traversable edges. On general graphs, deciding whether a single target is avoidable from one source is NP-complete even with a uniform cap of two and height intervals of length zero or two. We compare the proofs against enumerated surfaces, cut constraints, all connected labeled graphs through five vertices and 512 generated Boolean instances.

## 1. Which path must work?

A downhill connectivity screen may need to rule out an outlet, certify a possible route or determine whether an outlet is reached on every allowed terrain. The companion [possible-reach study](../L2/manuscript.md) gives one terrain realizing the union of all possible destinations. We ask if the corresponding intersection can also occur.

[Driemel et al.](https://arxiv.org/abs/1111.1651) studied imprecise terrains with independent interval uncertainty and steepest descent. Their core watershed asks about all induced flow paths, and their persistent watershed uses alternative destinations. Our universal quantifier ranges over height assignments. Within each assignment we require only **one** admissible path. We allow any nonincreasing step, and caps couple adjacent heights. These differences affect both the interpretation and the proof.

Let G be a finite simple undirected graph with n vertices. A surface h assigns each x a height in its closed interval [l(x),u(x)] with |h(x)−h(y)| ≤ C across each edge xy, for a common C > 0. Assume some admissible surface exists. Use rational input data for computation, real heights, and nonempty sources A. Write R(h) for all vertices reached from A, including A itself, using directed steps x→y with h(x) ≥ h(y). Flat edges permit travel both ways.

Let I be the intersection of all R(h), and F the reach of A using only arcs allowed on every surface. Always F ⊆ I. We call R(h) a minimum if it equals I. The condition concerns inclusion, since a minimum-cardinality set alone need not equal I.

## 2. Feasible boundaries

**Lemma 1.** A vertex is avoidable precisely when there is a set S containing A and excluding that vertex such that one admissible h satisfies h(y)>h(x) for every edge xy from x in S to y outside S. Call such an S feasible. The intersection of all feasible S is I, and a simultaneous minimum exists precisely when I itself is feasible.

**Proof.** For a fixed h the set R(h) has no traversable exit. Conversely blocking all exits keeps R(h) inside S. Intersecting these inclusions gives the claim, and any witness blocking the exits of I must reach all of I. ∎

Testing one S is a [difference-constraint problem](https://doi.org/10.1016/0004-3702(91)90006-6). Encode h(y) ≤ h(x)+c by an arc x→y with cost c. Put cost C in both directions per edge and add a reference vertex of height zero for interval bounds, using outgoing cost u(x) and incoming cost −l(x). A blocked exit x→y adds a strict inward bound h(x)<h(y). After scaling rational data to integers, replace each strict arc by cost −1/n. This preserves feasibility. In a feasible strict system a simple directed cycle with at least one strict arc must have strictly positive integer total before the perturbation, counting strict costs as zero. It has at most n strict arcs. No cycle therefore becomes negative. Conversely the perturbed system enforces strictness. Absence of negative cycles suffices by shortest-path potentials from an auxiliary source, translated to set the reference height to zero. This also justifies the 1/n mesh for tested cuts. Rational scaling by the product of input denominators uses polynomially many bits.

Within a connected component let d be the number of edges in a shortest path. Set

$$
L(x)=\max_z[l(z)-C d(z,x)],\qquad U(x)=\min_z[u(z)+C d(z,x)].
$$

By telescoping, L ≤ h ≤ U on every admissible surface. The triangle inequality gives both envelopes the cap property, so L ≤ U also suffices for consistency. A forced arc x→y occurs exactly when L(x) ≥ U(y). For the converse use h(v) = min(U(v), L(x)+C d(x,v)). It is admissible since both terms obey caps and dominate L. When L(x)<U(y), it has h(y)>h(x). In particular, for independent heights with ineffective caps, setting F to its lower bounds and all other vertices to their upper bounds blocks F's entire boundary.

## 3. Diameter classifies universal simultaneous avoidance

The [follow-up plan](diameter-plan.md) concerns a question suggested by the primary enumeration. For which graphs must a minimum exist **for every** consistent input and source set?

**Theorem 2.** On a connected graph with a common positive cap, the following are equivalent.

1. The graph has diameter at most two.
2. For every consistent input, every vertex set with no forced exit admits simultaneous blocking of its boundary.
3. For every consistent input and every nonempty source set, some surface realizes I.

Moreover, under these conditions F = I.

**Proof.** Assume diameter at most two and no forced exit from S. We can use real data by first observing that the finitely many simple cycles in the strict constraint graph allow a sufficiently small common perturbation whenever every cycle has nonnegative cost and each cycle containing a strict arc has positive cost. The same potentials proof as for rational data applies.

Suppose blocking is impossible. There is then a simple cycle with cost at most zero containing strict arcs, counted at cost zero. A cycle with only interior graph vertices and a strict arc must also use an ordinary cap edge, since strict arcs all go from outside to inside. Thus the obstructing cycle goes through the reference. Let y be the tail of its first strict arc after leaving the reference and x the head of its last strict arc before returning. The prefix up to y costs at least U(y), and the suffix from x costs at least −L(x). With k strict arcs, the middle costs at least (k−1)C. Hence

$$
L(x)-U(y)\ge (k-1)C.
$$

For k = 1 the edge x→y is a forced exit. For k ≥ 2 the difference is at least C. If x,y are adjacent this again forces an exit. Otherwise take a common neighbor z. If z is inside, L(z) ≥ L(x)−C ≥ U(y) forces z→y. If z is outside, U(z) ≤ U(y)+C ≤ L(x) forces x→z. This contradiction proves statement 2. Taking S=F gives a surface with F ⊆ I ⊆ R(h) ⊆ F, proving statement 3.

For the converse suppose the diameter is at least three. Rescale to C=2. Fix a vertex a of height 3 and a vertex t three edges away of height 1. All other intervals are [0,4]. Sources are a and every vertex at distance two from a. The following two surfaces are admissible since endpoints of an edge differ by at most one distance layer.

| Distance from a | 0 | 1 | 2 | ≥3 |
|---|---:|---:|---:|---:|
| First surface | 3 | 4 | 2 | 1 |
| Second surface | 3 | 2 | 0 | 1 |

The first excludes layer one, the second excludes all layers beyond two, so I equals the source set. On a shortest path a,b,c,t avoiding b requires h(b)>3, and avoiding t requires h(c)<1 because c is a source. This contradicts the cap on bc. Thus statement 3 fails. ∎

The quantifier over source sets matters. For a singleton source on a tree F=I by uniqueness of simple paths. A minimum also exists there. Set the connected forced region F to L. Each remaining component meets it through just one edge xy with x inside. On that component use the upper envelope clipped by the cone L(x)+C d(x,·) as above. This satisfies the connecting cap and strictly raises y above x because the exit is unforced. The components have no edges between them.

## 4. Deciding a single destination

**Theorem 3.** For general graphs, deciding whether there is a surface avoiding a specified target from one source is NP-complete, even for C=2 and integer endpoints with each interval of length zero or two. Deciding that the target is unavoidable is coNP-complete.

**Proof.** Lemma 1 gives a polynomial certificate consisting of a blocked set. For hardness reduce from satisfiability of clauses with at most three distinct variables. This standard NP-complete restriction follows from [Boolean satisfiability](https://doi.org/10.1145/800157.805047) by introducing a Boolean variable per binary circuit gate and encoding each gate's truth table with clauses of width at most three, requiring the output true and simplifying repeats and tautologies.

Given m variables, create fixed source s of height 6m and fixed target t of height 0. Assign variable i in 1,…,m a base b = 6(m−i)+1 and a hub with interval [b+1,b+3]. Give each nonempty clause a separate chain from s to t. In increasing order of variable index, insert three private vertices per literal, with successive heights or intervals as follows.

| Literal | Entry | Copy | Exit |
|---|---:|---:|---:|
| Positive | b+4 | [b+3,b+5] | b+3 |
| Negative | b+1 | [b−1,b+1] | b |

Join each copy to its variable hub. Join successive units along the chain and connect the chain ends to s,t with private fixed vertices as needed for descending steps of at most two. The six-unit spacing guarantees that all connectors can descend. The construction is polynomial. All edges including the hub links are undirected and have the same cap.

If a surface avoids t, every chain has a strict rise. Only a positive copy above b+4 or a negative copy below b can cause it. Two such obstructions of opposite signs for one variable are impossible, since the copies would differ by more than four via two hub edges. Assign each obstructing literal true and complete the assignment arbitrarily. Every clause is satisfied.

Conversely set copies and hubs to their upper endpoints for true variables and lower endpoints for false ones. These choices obey every cap. The chain for a clause is traversable in full exactly when all literals are false. It remains to rule out unintended routes via hubs. For a true variable each positive copy exceeds all neighbors and cannot be reached, and all negative copies lie below the hub. Thus the hub is unreachable. For a false variable the only exits from the hub are to negative copies lying strictly below all their neighbors. Such detours end there. Any successful walk contains a simple source-target path, which must therefore stay on a single chain. A satisfying assignment avoids t. These canonical surfaces also show that every constructed instance has a feasible input box independently of satisfiability. ∎

## 5. Small grids

![Two heights vary across two rows, with an extra row creating alternative paths](figure.svg)

*Figure 1. Derived examples registered for the follow-up.* Take cap 2, x in [3,5], y in [1,3] and all other heights as shown. The source is the upper left vertex. Panels A and B give admissible surfaces for the same two-row instance. The bottom corners are separately avoidable. Avoiding the left requires x>4, while avoiding the right requires y<2 because the center is always reachable. This is impossible simultaneously.

Adding the bottom row in panel C makes the middle-right vertex unavoidable. If x≤4 the left descent can continue through the new row. If x>4 then y>2, opening the right descent. There is no forced path to that vertex. The top-right height 1 cannot reach it, the arc from the source to x may fail, and the arcs from y to either adjacent height 2 may fail. Thus the intersection can exceed F even on a rectangular grid. Direct traversal of the 91 and 190 admissible mesh surfaces respectively confirms both examples. These witnesses show that the two phenomena are distinct.

## 6. Numerical checks

The [primary protocol](protocol.md) fixed the synthetic families and hypotheses before testing. We enumerated cuts by directed shortest-path closure, then computed I by intersecting all feasible sets containing the sources. We also computed F by graph traversal. Every 2 × 2 interval box received a separate enumeration of quarter-unit heights and direct comparison of boundaries, forced arcs, intersections and existence of a minimum. The mesh is sufficient even to preserve a surface's complete edge orientation by encoding each rise strictly and each equality in both directions. The cycle argument in Section 2 applies to this enlarged constraint list.

| Primary family | Consistent boxes / tested | Source queries | I larger than F | No minimum |
|---|---:|---:|---:|---:|
| 2 × 2, C=1 | 1,058 / 1,296 | 15,870 | 0 | 0 |
| 2 × 3, C=2 | 78,384 / 262,144 | 548,688 | 0 | 32 |
| 2 × 3, C=5 | 262,144 / 262,144 | 1,835,008 | 0 | 0 |
| Six-vertex chain, C=2 | 100,382 / 262,144 | 602,292 | 0 | 0 |

All 32 failures had singleton corner sources. The [first failing case](witness.csv) at index 144314 motivated Figure 1, tightening x from [0,5] to [3,5] and adding a row to force alternative routes. No primary grid gave a strict F gap. The [independent reviewer](review.md) checked all primary counts by separate lower-bound propagation and observed that the construction for two contradictory unit clauses also has an unavoidable target without a fixed path.

For the reduction we compared all subsets of the eight possible nonempty clauses on two variables without repeated variables, and all subsets of the eight three-literal sign patterns on three variables. The [graphs](graphs.jsonl.gz) gave 95 and 255 satisfiable formulas out of 256 respectively. Traversing the graph on each canonical surface agreed with Boolean evaluation on all 3,072 assignments across the 512 instances. Separate mixed-integer feasibility checks agreed on all 512 cases. Positive solutions were checked again by exact integer arithmetic and traversal. Numerical infeasibility reports alone would not prove unsatisfiability.

The [registered follow-up](diameter-plan.md) covered every connected labeled simple graph through five vertices, all choices of [1,1], [3,3] or [0,4] at each vertex with cap 2, and every nonempty source set. All 5,530,980 queries were feasible. Of the 772 graphs, precisely the 372 of diameter at least three had at least one unforced boundary that could not be blocked and at least one query lacking a minimum. Across the family 3,624 queries had an unforced but infeasible source boundary and 4,224 lacked a minimum. These counts can differ because the full unavoidable set can exceed the source set. No singleton-source failure or strict F gap occurred in this follow-up family. Its restricted interval choices do not exhaust the possible inputs. A [separate review](diameter-audit.md) checked the proof and independently confirmed the minimum counts.

## 7. Scope

The results distinguish forcing an individual route, forcing the existence of some route, and avoiding all optional destinations on one surface. For a small fixed graph, testing all cuts gives an exact method. The general hardness reduction relies on private clause paths and shared hubs. It gives no complexity classification for rectangular grids, planar graphs, or a singleton-source version of the diameter characterization. The examples are constructed arithmetic tests. Their proportions have no sampling interpretation. Flat traversal, independent interval choices apart from the cap, and the absence of a steepest-descent rule all limit hydrological interpretation. A forced destination need not receive water under a physical routing model.

[Data, code, methods and reproduction](README.md) · [Prior work, citation checks and access gaps](sources.md)
