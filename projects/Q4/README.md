# Q4 · Synthetic repeat classification under rounding

[Registered plan](protocol.md) · [Research note and proof](draft.md) · [Search record](sources.md) · [Independent check](review.md)

Joint rounding changes 993 synthetic cases at zero drift and 719 throughout the narrow uncertainty band. The wide band excludes any robust change on the continuous domain. Read the definition of robust change before applying the result.

## Replay

From this folder, with Python 3.12.14, mpmath 1.3.0, NumPy 2.3.5 and Matplotlib 3.10.8 as tested, run

```sh
python3 -B orbit.py > results.txt
python3 -B independent.py > independent.txt
MPLCONFIGDIR=/tmp/q4-plot XDG_CACHE_HOME=/tmp/q4-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

Keep assertions enabled. Font and renderer differences may change the figure hash. No downloads, random seeds or external data licenses are needed. The grid, model results and illustration are generated here. No third-party software or data are redistributed. Mathematical constants and conventions are explicit in the protocol. Only the decimal precision was motivated by the public documentation.

[grid.csv](grid.csv) encodes every input family by integer limits, step and decimal residuals. [edges.csv](edges.csv) gives half-open k ranges at zero and maximum drift before and after rounding. [switches.csv](switches.csv) contains nonempty counts and best witnesses per mode, angle, sign, band and direction. B_nano uses 10⁻⁹ rev/day. Errors in the last four fields are signed turns relative to 30 for the passing and failing encodings respectively. Margin is the minimum unsigned distance to a pass boundary. [results.txt](results.txt) aggregates counts and best witnesses, including zero rows. [independent.txt](independent.txt) lists loss and gain counts for the three principal rounding modes.

During development the first interval check failed at zero drift because the interval object did not support an ordinary scalar truth test as expected. The branch now explicitly tests positivity and uses the analytic zero-drift limit. No design or threshold was changed.
