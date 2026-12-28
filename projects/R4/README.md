# R4 • A daily release target that passes endpoint checks but forces a head dip

[Methods paper](draft.md) · [Protocol](protocol.md) · [Independent checks](review.md) · [Sources and prior work](sources.md)

In 66 of 192 synthetic cases the volume feasible under endpoint checks exceeded the maximum continuously feasible volume by at least 0.02 dimensionless units, even when the continuous case relaxed turbine capacity. Three tied cases have a gap of about 0.474. A separate historical thinning test found two and four days with hidden hourly dips in 2024 and 2025 after suppressing near ties. The historical benchmark is descriptive. No model was fitted to that facility.

## Reproduce offline

Python 3.12.14 and NumPy 2.3.5. Run in this folder with assertions enabled. All inputs are fixed. No simulation seed.

```sh
python3 -B grid.py > grid.txt
python3 -B tangent.py > tangent.txt
python3 -B analytic.py > analytic.txt
python3 -B observed.py calibrate > calibration.txt
python3 -B observed.py test > observed.txt
python3 -B proxy_check.py > proxy_check.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

For optional data retrieval in a separate copy run `python3 -B download.py`. This replaces [hourly inputs](hourly.csv.gz) and [response metadata](archive.csv). The public API may revise records or response formatting. The replicated analysis uses the archived numerical values, quality codes and timestamps. The two year-boundary midnights occur in both adjacent requests. Matching duplicates are collapsed and conflicting ones rejected.

## Outputs

* [Grid](grid.csv) gives each synthetic case and witness rates in thousandths of a volume unit per block. The first six input columns are unscaled. Full enforces both constraints continuously, ends checks only block endpoints, head enforces only the head floor continuously. Constant, uniform and no_tail modify the full case. Gap bounds compare ends against head. [Witness](witness.csv) gives exact fractions in unscaled units. Margin columns are storage minus required storage. [Grid summary](grid.txt) certifies 64 cases and leaves six unresolved. [Independent continuous bounds](tangent.txt) resolve all 192. [Analytic check](analytic.txt) verifies the three largest gaps.
* [Benchmarks](calibration.csv) were frozen on 2023. [Daily proxy](daily.csv) includes test-year minima, thinned minima and opening-hour mean. [Observed comparisons](observed.csv) use omit=0 for all months and 1–12 for one-month deletions. Eligible counts coarse passes. Margin 0 uses strict shortfall, margin 0.10 includes equality at 0.10 m. All ignores the quality mask. Rounded is the 1 µm tie sensitivity. [Independent check](proxy_check.txt) covers the 10th percentile.
* [Figure](figure.svg) combines two separate evidence sources. It makes no causal comparison between synthetic rates and observed elevations.
