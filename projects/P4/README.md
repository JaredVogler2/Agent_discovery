# P4 · When event dates dominate a sparse travel-time measurement

[Technical note](draft.md) · [Proof](proof.md) · [Independent review](review.md) · [Search record](sources.md)

In this synthetic chain, all assignments of 2m+1 equally spaced dates admit a contrast that removes station offsets, linear drift and event origins. Yet the ratio of best to worst admissible error thresholds grows as **e m^m**. This conclusion requires unrestricted affine trends. A tight drift cap can rescue a weak schedule. A layered example demonstrates a remaining physical ambiguity even with perfect picks.

## Reproduction

[Initial plan](protocol.md) ac27e53 and [leading constant follow-up](extension.md) 7658501 specify all deterministic inputs. No random seeds or field data. The active-row closure in touch.py is post hoc and preserves the original brackets. From a disposable copy of this directory, keep assertions enabled. Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8.

~~~sh
python3 -B exact.py
python3 -B sweep.py
python3 -B stress.py
python3 -B touch.py > touch.txt
python3 -B predict.py > predict.txt
python3 -B asymptotic.py
python3 -B domino_check.py > domino_check.txt
MPLCONFIGDIR=/tmp/p4mpl python3 -B figure.py
~~~

- [design.py](design.py) provides oriented pairs, schedules and incidence matrix. [analytic.csv](analytic.csv) gives exact margins and maximum absolute witness slope per unit probe. [extrema.csv](extrema.csv) includes the first lexicographic day vectors attaining each extreme in protocol order.
- [stress.csv](stress.csv) gives certified millisecond bounds and the initial decision at 1 ms per pick. The cap applies to each hypothesis. [touch.txt](touch.txt) gives m, schedule, signal, cap and exact discrepancy for every nonzero-width interval. Solver-dependent roundoff can change which rows need reconstruction.
- [growth.csv](growth.csv) records dimensionless bounds normalized as indicated in its header, rounded to 12 significant digits from exact fractions. [predict.txt](predict.txt) and [domino_check.txt](domino_check.txt) are independent checks described in [review.md](review.md). The [figure](schedule.png) uses the stress and growth tables.

No external assets, ownership claim, field validation or patent conclusion.
