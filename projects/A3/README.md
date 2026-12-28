# A3 · Rounding and the direction of a precision-weighted mean

[Research note](manuscript.md) · [Literature and access log](sources.md) · [First registration](protocol.md) · [Bound registration](bound-plan.md) · [Independent finite audit](review.md) · [Independent bound audit](bound-review.md)

This study uses entirely synthetic integer tables. No downloaded datasets, stochastic seeds, personal information, or external code packages. Tested with Python 3.12.14. Run in this directory.

```sh
python3 -B search.py
python3 -B audit.py
python3 -B independent_a3.py
python3 -B bounds.py
python3 -B bound_verify.py
python3 -B figure.py
sha256sum -c SHA256SUMS
```

* [grid.csv](grid.csv) gives counts per n of eligible exchange pairs, ordered control pairs, exchanges retaining standard error ambiguity if controls exist, and products. Reflections and distinct orders count separately. These are construction counts, not frequencies in observed data.
* [raw.csv](raw.csv) records both worlds of the first, maximum and maximum retaining SE ambiguity for each feasible n in this class. World and study numbers start at zero. Counts a,b correspond to the two arms. [audit.py](audit.py) prints the full releases, compatible cases, interval comparison and minimum scaling factors for the selected witnesses.
* [cells.csv](cells.csv) stores clipped intervals in units of 1/200, inclusion flags and suprema. [integer-cells.csv](integer-cells.csv) records per-denominator integer maxima across cells. Empty entries indicate no admissible rates.
* [bound.csv](bound.csv) stores both versions of the sharpness sequence at each exponent, ordered as n,a,b triples. The first construction uses one event of difference per study. The second gives equal absolute effects. The last column is the squared standardized magnitude. Exact fractions determine every decision. [Figure](bounds.svg) uses decimal rendering only.

Synthetic research artifacts are supplied within the repository. No separate third-party data license is needed.
