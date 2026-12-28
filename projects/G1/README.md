# G1 · Overlaps under fixed pooled richness

[Protocol](protocol.md) · [Draft](manuscript.md) · [Sources](sources.md) · [Independent review](review.md) · [Reserve](reserve.md)

Run from the repository root with CPython 3.12.14 and its standard library. No network, stochastic steps, third-party dependencies or input datasets are needed.

```sh
python3 projects/G1/study.py && python3 projects/G1/followup.py
```

The first script regenerates [raw counts](raw.csv.gz) and [summary](summary.csv) and checks the protocol. The second runs the exploratory strictness check and creates [Figure 1](covariance.svg). The tables are deterministic mathematical enumerations created here. No external data, licensed software copies or observations were incorporated. No separate license or ownership claim is made. Confirm licensing with the repository maintainer before redistribution.

In the compressed CSV, n is the number of surveys, G the pool size, r the ordered row sizes and c the edge overlaps. The count is the number of labeled matrices with that profile. Only positive counts are stored. Vertices start at zero. Path edges follow vertex order, star edges run from 0 to increasing leaves, pair uses 01 and 23, branch uses 01,02,03,34 and triangle uses 01,12,20. The summary reports counts of margin vectors, observed profiles, pairwise box profiles and the two maximum objective gaps above the independent minimum. Negative and zero columns count eligible margin vectors by covariance sign. On the triangle control the gaps and covariance columns are unused and set to zero.

SHA-256 for the recorded outputs on the stated environment follows. Different compression libraries can change compressed bytes.

```
1f3c53b60ea25e9e2aaa44fa90caf840d9689e3a3a6c983c07160c4ea56a7317  raw.csv.gz
e71070e646a1738d664ef550d2fe1f368003b169405200d269d87efee1f68d3f  summary.csv
```
