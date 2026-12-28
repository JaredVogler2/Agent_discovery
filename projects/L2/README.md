# L2 · Possible downhill connections under coupled height uncertainty

[Draft and proofs](manuscript.md) · [Initial plan](protocol.md) at 99d2069 · [Route follow-up](path-plan.md) at e89fbe2 · [Independent review](review.md) · [Prior art](sources.md)

Three graph searches produce one admissible terrain that realizes all possible destinations from a source set. The proof requires travel along any edge meeting its minimum drop, with caps on the same graph. The primary 2 × 3 route-specific failure prediction did **not** hold. Subsequent classification found eight other failing routes among 98 on that same grid. The draft distinguishes these tests. No assertion about actual drainage follows.

## Reproduce

Run from this folder using CPython 3.12.14 on Linux, keeping assertions enabled. The main analysis and figure use only the standard library. The independent review requires NumPy 2.3.5. Optional PNG decoding requires Pillow 13.0.0. There is no sampling or seed.

```sh
python3 -B exhaustive.py > exact.txt
python3 -B raster.py > raster.txt
python3 -B paths.py > paths.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
python3 -B independent.py
```

For an optional refresh, first run in a disposable copy with an empty external cache. Compare the new manifest to the archived one before analysis.

```sh
cache=$(mktemp -d)
python3 -B retrieve.py "$cache"
grep '  tiles.csv$' SHA256SUMS | sha256sum -c -
```

A fresh working directory containing scripts and SHA256SUMS regenerated the arrays from cached PNGs, then all analysis, illustration and independent checks. All twelve listed hashes matched. Other compression library versions may alter compressed bytes. [Tile digests](tiles.csv) also cover uncompressed heights and individual source PNGs.

## Evidence

- [Graph code](reach.py) implements propagation, envelope construction and certification. [Summary](exact.txt) and [all small cases](cases.csv.gz) record one row per interval input. Box index is zero-based in Cartesian product order, last vertex varying fastest. The weak and strict interval choices are (0,0), (0,1), (0,2), (1,1), (1,2), (2,2). Mixed choices are (0,0), (0,2), (2,2). Surface counts include every integer assignment in the box satisfying all caps. Independent and exact columns hold space-separated destination masks, vertex i in bit i, one per source in vertex order followed by the two corners together. Path columns only concern the original weak-drop route. A blank indicates inapplicability or infeasibility.
- [Block counts](blocks.csv) and [totals](raster.txt) report vertices including the source. Rows and columns are zero-based block indices. Recorded reference is blank where original heights violate caps. On valid blocks, exact is the simultaneous possible set size. For the descriptive count of blocks lacking positive heights run `python3 -B -c 'from raster import inputs; print(sum(max(z)<=0 for *_,z in inputs()))'`.
- [Route classifications](paths.csv) and [totals](paths.txt) use row-major vertex IDs concatenated in chain order. Preserve leading zeros as text. Each row includes the number of failing anchor probes and first witness when available. The reviewer independently checked the primary study, before the route classification. The follow-up code cross-checks direct chain propagation and directed cost reachability against the triangle condition.

## Terrain attribution

Four [AWS Open Data Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) from Mapzen, retrieved 2026-12-28 UTC. United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. Global ETOPO1 terrain data from the U.S. National Oceanic and Atmospheric Administration. See [attribution and source terms](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) and [sources by zoom level](https://github.com/tilezen/joerd/blob/master/docs/data-sources.md). The response did not give individual source imagery headers. Each archived .z file is the corresponding [Terrarium](https://github.com/tilezen/joerd/blob/master/docs/formats.md) tile decoded to 65,536 little-endian signed 32-bit integers at 1/256 m, row-major and zlib compressed. No resampling or further corrections. The elevation scenarios and analyses are independent of the source agencies.
