# Internal verification

The lead reviewed the development and transfer pattern tables before comparing objectives. These checks use [GLAMOS data and derived tables](credits.md) under CC BY 4.0.

## Geometric layer

The [scanline audit](scanline.py) downloads the three archives, checks hashes and reads polygon vertices directly from SHP bytes. It intersects each ring with horizontal lines at base-grid centers. Paired crossings delimit intervals by parity, including holes. Add horizontal edges and vertices explicitly. No geometry repair was required. This method does not import the original tiling, geometry or overlay code. It uses the archived record-to-ID dictionaries.

[Results](scanline.txt) agree for all 6,450 record counts and every original ID pair in both 20 m grid intersections. This checks base occupancy. Neighborhood tables and other resolutions use the investigator's rasterization. For a network replay run `python3 scanline.py` here and compare stdout with the saved file.

## Assignment layer

The [independent audit](independent.py) keeps every pattern row separately in one global linear program. Each candidate pair has a nonnegative variable and each identity has total incident weight at most one. Each pattern has a coverage variable capped both at one and by the sum over all eligible pairs. Maximize weighted coverage.

Round the candidate solution to integers and check primal inequalities. Scale dual prices by one million and round to integers. Check nonnegativity, every dual inequality and agreement of the feasible integer objective with the floored dual bound using integer arithmetic. Both calculations use the same solver family. The checked inequalities show the binary solution is feasible and exclude a larger integer objective. Integrality in general does not follow.

The [first comparison](independent-dev.txt) and [second comparison](independent-transfer.txt) passed all 13 checks each. At 40 m the rates are 2.546859% and 1.558016% of shared mapped footprint. Neither a temporal trend nor physical loss follows from the difference. Normalized parent links allow descendants to share a parent, so high parent agreement can coexist with unavoidable one-to-one disagreement.

Lead Crossref bibliographic search on 28 December 2026 for “glacier inventory drainage divide change glacier split matching uncertainty glacier outlines intersection Switzerland” returned [Randolph Glacier Inventory](https://doi.org/10.63253/q119a96e) metadata. This was a weak search for mathematical overlap. Priority remains open in spatial matching and tracking across segmentations.
