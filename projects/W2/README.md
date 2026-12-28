# W2 • Measuring diffusion with a moving pulse and a dark turn

[Manuscript](draft.md) · [Initial plan](protocol.md) · [Follow-up](followup.md) · [Derivation](proof.md) · [Independent checks](review.md) · [Prior work](sources.md)

A proposed null measurement converts pitch changes to moments of a thermal profile. In 108 synthetic settings the sharp ideal interval was 41.16% narrower at the median than separate use of the same three pitches. A hidden timing change excluded the true diffusivity in all 108 cases, usually silently. There is no hardware validation.

## Offline replay

Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and SymPy 1.14.0. All data generated locally, no third-party data license required. Deterministic full factorial with no random draws. From this directory run

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B generate.py
python3 -B infer.py > results.txt
python3 -B independent.py > independent.txt
python3 -B timing.py > timing.txt
python3 -B exact.py > exact.txt
python3 -B balanced.py > balanced.txt
python3 -B grid.py > grid.txt
XDG_CACHE_HOME=/tmp/w2cache MPLCONFIGDIR=/tmp/w2mpl python3 -B figure.py
sha256sum -c checksums.txt
```

The original inefficient search ran to its queue cap on some cases. Recreate this historical failure separately with `python3 -B search.py > rounded.txt` (several minutes). Its [results](rounded.csv) and [summary](rounded.txt) remain archived. [balanced.py](balanced.py) changes queue order and reports actual remaining edges. Hashes cover the main replay. Last digits or chart bytes may depend on local numerical and graphics libraries.

- [Input table](inputs.csv) gives mode, case, generating parameters, T, additional shift, four pre-display signals, exact matches and binary lower endpoints as integers in units 2^−bits. Upper endpoint is one unit larger. Only delay and match data enter estimation.
- [Intervals](intervals.csv) use bits=0 for exact. One uses n=1, separate uses three root bounds and joint uses the Hankel or weighted mean constraints. Empty entries have lower>upper. [Witnesses](witnesses.csv) give endpoint age pairs and first weights, at each delay for feasible ideal fits. [Timing](timing.csv) compares unrestrained widening with common shift per gate.
- [Box results](balanced.csv) and [summary](balanced.txt) use outer edges, inner feasible values, intercept B for each inner example, and number of popped rectangles. [Exact rational and algebraic audit](exact.txt) counts primal measures and polynomial rejection types. [Independent witness audit](grid.txt) covers all inner pairs. Units are µm, µs and mm²/s. Each pitch index n means 60√n µm.
