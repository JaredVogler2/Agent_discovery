# Independent assessment of M4

I read only the M4 protocol and the K2 levels input before this review. Run `python3 -B independent.py` here with standard Python 3.12.

A symbol rectangle's minimum and maximum differences alone determine both failures. Promise fails if the extremes span −d and +d. Certificate fails if they span either −d to 0 or 0 to +d. Replacing fibers by hulls leaves these extremes unchanged. To repartition, start at the first uncovered point and assign the consecutive block through the right end of a covering hull. Continue strictly to the right. A used hull cannot be chosen twice. Shrinking rectangles preserves the guarantee, including for unequal domains.

For equal domains label the B spaced representatives in order. A certificate cannot merge two representatives since the neighboring vertex can equal one and differ from the other by d or more. Under promise, merging three consecutive representatives fails against their middle value. Two adjacent vertices merging the same representative gap generate opposite promised signs in the same rectangle. Conversely, merge adjacent blocks of d integers at the chosen gaps. Opposing differences ≥d in magnitude require each report to span a common block boundary because single-block values differ by at most d−1. This contradicts edge disjointness. Exclude isolates from the gap characterization.

For any graph with equal clique and chromatic number k≥2 the exact promise alphabet is B−floor((B−1)/k). A k-clique must use disjoint gaps, and a k-coloring permits cyclic gap allocation with at least that many skips per vertex. All 64 four-vertex graphs have this equality, verified directly. A compatible set of k codebooks is necessary on the clique and sufficient by coloring. Therefore my checker searches such sets with repetition allowed for self-compatible codebooks. Enumerating symbol pairs directly and testing all arbitrary and consecutive partitions gave agreement for 11,648 graph/threshold/width/rule cases and all 2,250 unequal two-domain minimum comparisons. With at least one edge the two-endpoint bound q≥ceil((B+1)/2) shows a bit advantage of at most one, attained e.g. B=3 on one edge. For arbitrary graphs even B=5 and q=4 test ordinary four-colorability by one skipped gap per vertex, so the decision is NP-hard even for a fixed two-bit budget.

I read only unit, hemisphere, month, year, delta, L and B for the application. I recomputed common-grid cuts and tested every cyclic shift via rectangle endpoints. These sums use the fixed width per vertex counted once per comparison setting.

|Graph|Settings|Symbol tight|Bit tight|Fewer symbols|Fewer bits|Private certifies|Bit sums lower / achieved / private / common unmerged|
|---|---:|---:|---:|---:|---:|---:|---|
|Path|240|82|138|198|161|31|461 / 579 / 740 / 792|
|Complete|240|46|102|170|73|21|509 / 667 / 740 / 792|

No common certificate or promise rectangle failed. Many private bins admit a promised sign together with a small difference of opposite sign or equality. They do not generally support unconditional sign claims. The clique intersection lower bound allows substantial slack on unequal ranges. No optimality claim follows from this enumeration for settings with nonmatching bounds.
