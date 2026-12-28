# O3 • What changes when angular coverage intervals just touch?

[Manuscript](manuscript.md) · [Pre-analysis plan](protocol.md) · [Interval follow-up](bounds-plan.md) · [Independent check](review.md) · [Searches and data](sources.md)

A tiny angular perturbation can change the measure of sectors covered by a collection of axes. It can also reverse the expected effect of deleting an axis on the contrast between two coverage rules. In a synthetic coarsening of anonymous 2021 geometry, accounting for within-bin variation reduced squared error by 58.6% for 185 contact cases. An infinitesimal perturbation model did slightly better. The predicted frequency of interval tightening failed sharply.

Historical mathematical exercise only. No actual closures or wind observations. The measures here have no operational interpretation.

## Replay

Linux, CPython 3.12.14 and [pinned packages](requirements.txt). No random seed or sampling. Run from this directory. Download the public-domain [OurAirports](https://ourairports.com/data/) historical CSVs into a separate writable directory. The first two commands after installing dependencies can be skipped for offline calculation from geometry.csv. A new directory with scripts alone and fresh source downloads regenerated all CSV and TXT outputs and the figure byte for byte. Rendering can differ between systems.

```sh
python3 -m pip install -r requirements.txt
python3 -B extract.py /tmp/O3-cache > /tmp/O3-extract.txt
cmp /tmp/O3-extract.txt extract.txt
python3 -B check.py > check.txt
python3 -B historical.py > historical.txt
python3 -B independent.py > independent.txt
python3 -B bounds.py > bounds.txt
python3 -B figure.py
```

* [extract.txt](extract.txt) gives upstream URLs, hashes and exclusions. geometry.csv lists anonymous patterns separately for grid origin 0 and 5 degrees. Site indexes are local to each grid. gaps_deg[i] runs from axis i to i+1 with wrap. offset_ndeg is the signed deviation of each finer axis from its rounded value in billionths of a degree, an integer storage convention. Add reciprocal_error_ndeg to check the second end.
* synthetic.csv reports counts by number of axes and contact separation threshold 2a, with orders and paired_orders for permutation checks. check.txt summarizes. No discrepancies are allowed by assertions.
* deletions.csv records adjacent gaps g,h, a, tie status and ΔG for the finer heading (fine), other end (high) and five predictors. Positive means the angular difference between the two quantifier rules grew. metrics.csv includes sign mismatch counting zeros and opposite for strictly opposite signs. historical.txt lists MSE in order nominal, uniform-bin, infinitesimal, strict, zero. independent.txt reports all then tied primary rows.
* extrema.csv compares exact shared bounds and independent gap relaxation by a,g,h. bounds.csv gives counts, mean widths, mean worst absolute errors and empirical mean squared errors. a30 denotes the original 185 contacts. bounds.txt summarizes. Mean angular errors are in degrees and squared errors in square degrees.
