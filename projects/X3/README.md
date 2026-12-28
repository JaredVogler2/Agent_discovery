# X3 · Two-clock crossing bounds

[Registration](protocol.md) · [Proof and figure](draft.md) · [Searches](sources.md)

The abstract model permits two order changes under an affine hold. A constant hold or a common readout shift cannot hide a reversal between matching endpoint signs. A smooth nonincreasing hold can admit arbitrarily many changes even at bounded slope and variation. All inputs are dimensionless and synthetic.

## Replay

Tested on Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The primary tests require only the standard library. Use assertions. No external datasets, laboratory procedures or random seeds. From this folder run

```sh
python3 -B design.py
python3 -B events.py > results.txt
python3 -B stress.py > stress.txt
python3 -B independent.py > independent.txt
python3 -B repeated.py > repeated.txt
python3 -B repeated_check.py > repeated_check.txt
MPLCONFIGDIR=/tmp/x3-plot XDG_CACHE_HOME=/tmp/x3-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

Platform math libraries, solver versions and font rendering may affect trailing digits or hashes.

- [Grid](grid.csv) stores exact scaled thresholds, exponent pairs and inclusive integer limits for duration and hold. The code regenerates the same families internally.
- [Checks](checks.csv) reports predicted tie hold, normalized tie position and direct sign counts per family and duration. A negative boundary is a formal extrapolation. [Summary](results.txt) records aggregate counts.
- [Margins](margins.csv) gives nominal holds and direct signed event differences. In zero-margin rows the maximizing sample is the right endpoint and no strict reversal exists. [Stress checks](stress.txt) exercise capped and smooth examples. [Independent output](independent.txt) checks the table via separate numerical optimization.

[Repeated excursion bounds](repeated.md) extend the study to nonzero hold tolerances. The original manifest covers the initial tests. The two additional commands reproduce the bracket and optimization tables.
