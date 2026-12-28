# L1 · Reciprocal electricity interchange timing

The [draft](manuscript.md) analyzes signed timing injections on archival reports. Both registered scoring methods found 236 of 240 displacements before added label errors in 2024. Apparent robustness advantages depend on which voting rule is used. See [registration](protocol.md), [prior work and data rights](sources.md), [independent verification](review.md) and [separate 2025 test](holdout/README.md).

Run from this folder with Python 3.12.14. All primary scripts use the standard library. The independent implementation additionally uses NumPy 2.3.5. No randomness or network required.

```sh
python3 -B study.py
python3 -B check.py
python3 -B audit.py
python3 -B figure.py
python3 -B review_check.py
sha256sum -c SHA256SUMS
```

Optional `python3 -B retrieve.py` in a disposable copy downloads about 204 MB from EIA and overwrites the subset and its provenance. Use an English time locale for AM/PM parsing. Historical releases may change. Compressed byte hashes can also depend on Python and zlib. [raw.csv.gz](raw.csv.gz) holds 405,920 rows with 2024 window starts MM-DD, relative UTC hour ending −2 to 169, reporter, reciprocal neighbor and original MW. Missing values are preserved. Source data from U.S. Energy Information Administration, EIA-930, 2024 files retrieved 2026-12-28.

* [training.csv](training.csv) records both training lag, quality flag and zero-lag correlation columns, then eligibility and membership.
* [labels.csv](labels.csv) contains each retained pair's five distinct displacement configurations, status and lag with zero-lag correlation. A blank lag means erasure. The signed shifts sa and sb are relative to alphabetically ordered a and b.
* [trials.csv](trials.csv) includes incident degree, retained total, visible and correctly aligned incident counts, loss for the injected truth, nearest rival gap, decisions and correctness indicators. J and L mean Hamming and fractional vote, suffix 1 adds every single-label substitution.
* [weekly.csv](weekly.csv) separates controls and slips. C denotes the exploratory count comparator added after outcomes. J1_only and L1_only count paired disagreements.
* [check.py](check.py) exhausts the small graphs. [audit.py](audit.py) reports weekly omission ranges, with denominator 200 per deletion in the original test. [figure.py](figure.py) draws the weekly totals.
