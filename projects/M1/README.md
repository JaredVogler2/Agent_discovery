# M1 · Which downhill destinations are unavoidable?

[Manuscript and proofs](manuscript.md) · [Primary protocol](protocol.md) at e2843f6 · [Follow-up](diameter-plan.md) at 0656127 · [Prior work](sources.md) · [Primary review](review.md) · [Diameter review](diameter-audit.md)

A single terrain need not avoid all separately avoidable destinations. The universal guarantee for every permitted input and source set holds exactly for connected graphs of diameter at most two. With one specified source and target, deciding avoidance is NP-complete on general graphs. The results concern nonincreasing paths under a common height-difference cap. The note gives rectangular examples but no claim of grid hardness.

## Reproduce

Linux, CPython 3.12.14, [pinned packages](requirements.txt), GNU g++ 14.2.0 with C++17 for one reviewer. Keep Python assertions enabled. All inputs are generated deterministically, with no external datasets or randomized sampling.

```sh
python3 -B grid.py > grid.txt
python3 -B reduction.py
python3 -B sat_check.py > sat.txt
python3 -B diameter.py > diameter.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
python3 -B review_graph.py
g++ -O3 -std=c++17 review_mesh.cpp -o /tmp/m1-review
/tmp/m1-review
python3 -B diameter_audit.py
```

All 13 listed hashes matched in a fresh directory populated only with scripts and hashes. The two primary independent checks reproduced there as well. Compression versions or mixed integer solver choices may alter binary hashes or select different valid heights. Every returned height vector is checked exactly. [Independent graph counts](diameter_audit.txt) use a separate implementation.

## Evidence guide

- [Grid summaries](grid.txt), [counts per source](grid.csv), [witnesses](witness.csv). Read sets as decimal bit masks with bit i identifying row-major vertex i. The box index uses lexicographic Cartesian products with the final vertex varying fastest. The 2 × 2 alphabet is (0,0), (0,1), (0,2), (1,1), (1,2), (2,2). The other alphabets use singletons 0 through 5, then [0,5], [1,3]. Witness heights are integer ticks of 1/n on n vertices. F is reachability via forced arcs, I is the intersection across all surfaces. The gap column counts F ≠ I and no_min counts unattainable intersections.
- The four grid .bin.gz files decompress to one little-endian unsigned 64-bit cut mask per box, bit S set if boundary S is simultaneously blockable. Zero means inconsistent. This is followed for each source in grid.csv order by three unsigned byte arrays of one entry per box, giving F, I and the minimum-exists flag. Inconsistent entries in those arrays are zero-filled.
- [Generated graphs](graphs.jsonl.gz) use vertex 0 as source and 1 as target. Signed integers encode literals, with mask selecting clauses in [generator](reduction.py) order. Owners map unfixed vertices to 1-based variable numbers and fixed vertices to zero. [Formula checks](formula.csv) give Boolean solution counts and integer tick heights for each optimizer witness. Empty witness means an infeasibility report. [sat_check.py](sat_check.py) uses binary inside indicators b and integer heights H in ticks. On each oriented edge i→j impose Hⱼ−Hᵢ ≥ 1−(2n+1)(1−bᵢ+bⱼ), plus ordinary cap constraints. This is binding only on exits. The source is inside, the target outside.
- [Diameter follow-up](diameter.csv) encodes the graph by a mask over all unordered pairs in lexicographic order. Boundary counts indicate no forced exit from the source set but failure of joint blocking there. This is distinct from testing a minimum at the larger set I. [Grouped counts and rectangular mesh checks](diameter.txt) accompany [the figure](figure.svg).
