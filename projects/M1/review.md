# Independent M1 review · 2026-12-28 UTC

I consulted only protocol.md and graphs.jsonl.gz before assessment. From this directory run

```sh
python3 -B review_graph.py
g++ -O3 -std=c++17 review_mesh.cpp -o /tmp/m1-review
/tmp/m1-review
```

## Cuts and forced arcs

For a fixed surface, R is itself a blocked-boundary set, and reach is contained in any such set with the same source inclusion. Hence intersecting all feasible sets gives I. If I is feasible, the corresponding reach must equal I. Conversely any simultaneous realization proves feasibility of that boundary.

Write the constraints as lower bounds on height differences and add a reference vertex for box bounds. A directed cycle in a feasible strict system cannot have positive total, or zero total with any strict member. On a simple cycle a negative total is at most −1 for integer data. At most n strict edges occur (even fewer on a cycle through the reference vertex). Thus replacing every strict inequality by a gap of 1/n preserves feasibility, since no cycle becomes positive. Rational data may first be scaled. This also gives certificates of polynomial bit length.

The greatest possible increase from x to an adjacent y is min(C,U_y−L_x), where U and L are tightened extrema. Indeed set x at its tightened minimum, then take the pointwise minimum of the upper envelope and the upward distance cone based at x. This respects every lower bound by the lower envelope's Lipschitz property. As C is positive, the forced-arc prediction follows. On independent boxes set F low, all other vertices high, to block all outgoing edges together. On a tree with one source, failure of one forced arc along the unique simple path can be realized on some surface, sufficing to exclude the endpoint.

## Hardness and witnesses

The clause construction withstands the bypass objection. Under a true assignment to variable i, positive copies are higher than each neighbor and unreachable from the source. The hub has no other possible incoming arc, since all negative copies lie below it. For a false assignment, negative copies are strictly lower than every neighbor, and therefore dead ends. The only exits from the hub go to these dead ends. A detour through any hub thus cannot contribute to a successful canonical source-target path. On a simple path restricted to a chain one cannot exploit reversals. All remaining fixed connectors descend, and a chain opens exactly when all its literals are false.

Conversely, on arbitrary heights avoiding the target, each chain needs a strict rise. Only a positive copy above b+4 or a negative copy below b can supply one. Choosing both signs for the same variable would require a difference exceeding four despite a two-edge cap path. Choose each blocked sign as true and complete the remaining assignments freely. Connectors need only polynomial size. Together with the blocked-cut certificate this establishes the claimed general-graph hardness from ordinary 3-SAT with distinct variables per clause.

A single source serving the unit clauses x and ¬x with one shared target witnesses I strictly larger than F. The target is unavoidable by inconsistency. Any simple source-target path staying on one chain can be blocked by a canonical assignment, while no path through a hub succeeds even on canonical surfaces. If the common target is split into separate endpoints, each can be avoided by the corresponding satisfying assignment but both cannot be avoided together. This proves the second existence claim even with one source.

## Computational checks

The Python checker recovers each clause by following its actual chain after removing hubs. It checks gadget intervals and adjacencies, canonical admissibility, and direct reach on all assignments. For two variables 95/256 formulas were satisfiable with 128 avoiding assignments among 1,024. For three variables the corresponding totals were 255/256 and 1,024/2,048. All matched. I used the reduction proof to cover noncanonical heights rather than repeating a mixed-integer optimizer.

The C++ check propagated integer lower bounds for every cut and compared forced reach and simultaneous minima. Four-vertex mesh enumeration independently checked every nonempty blocked set, forced arc, intersection and realization decision. All comparisons agreed.

|Graph, cap|Feasible boxes|Source cases|I larger than F|No simultaneous minimum|
|---|---:|---:|---:|---:|
|2×2, 1|1,058|15,870|0|0|
|2×3, 2|78,384|548,688|0|32|
|2×3, 5|262,144|1,835,008|0|0|
|Chain, 2|100,382|602,292|0|0|

These tiny panels provide no empirical example of strict forced-reach failure. General graph hardness does not establish hardness for rectangular topography or steepest-descent routing. In particular the 32 cases show why testing single-target unavoidability alone cannot establish a simultaneous minimum.
