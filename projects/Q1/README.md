# Q1 • Can pairwise agreement hide incompatible marine corrections?

[Paper and figure](draft.md) · [Source record](sources.md) · [Independent checks](review.md)

The primary search failed. Across the specified readings, the full pointwise uncertainty envelopes make the correction sets intervals. With separated calendar supports, pairwise overlap then suffices. A follow-up imposing a shared standardized marine error found a synthetic counterexample. It requires at least 10.49 radiocarbon years of inter-date marine error variation when pairs are coeval. Either allowing five calendar years of mismatch or widening lab budgets from 20 to 25 removes that requirement. The examples concern deterministic compatibility. There are no site measurements or inferred regional changes.

## Reproduce

Use Python 3.12 standard library, assertions enabled. Run from this directory. Two official public tables are fetched into ignored inputs. [Table hashes](curves.sha256) are verified by connect.py. If upstream data change the verification will stop. The complete rational search may take several minutes. No randomization.

```sh
python3 -B retrieve.py inputs > downloaded.tmp
cmp downloaded.tmp curves.sha256
python3 -B connect.py > connect.txt
python3 -B search.py > primary.txt
python3 -B follow.py
python3 -B check.py > boundary.txt
python3 -B pair_check.py > pair_check.txt
python3 -B spread.py
python3 -B witness_check.py
python3 -B figure.py
sha256sum -c SHA256SUMS
```

For offline reproduction with identical files already in inputs, skip the first two commands. [Model code](model.py) uses continuous piecewise-linear interpolation at the union of curve knots. The projection and witness checks use fractions. SVG coordinates use display rounding.

## Evidence map

* [Primary plan](protocol.md), [output](primary.txt) and intentionally header-only [candidate file](candidate.csv). The output lists eligible x, gaps, tested anchor combinations after pruning and best positive candidate. [Continuous-reading extension](connect.txt) is a post hoc sweep.
* [Shared-error registration](shared-plan.md), [catalog](catalog.csv) and [selected examples](triples.csv). Blank score means no positive candidate retained or a count-only independent control at nonzero w. Reference values are in radiocarbon years. The primary shared example is tagged shared1. The shared1/2 and shared0 tags denote sensitivity searches with less atmospheric error. The nominal0 tag denotes a search on both mean curves.
* [Individual supports](details.csv), [joint checks](checks.csv), [pairwise witnesses](witnesses.csv) and [grid transitions](boundary.txt). Closed intervals use lower:upper, with components separated by spaces. Pair indices are zero based. The witness field gives one common correction followed by three ordered calendar ages for compatible coeval mean or independent and fixed-shift checks. When separated is zero, the intersection column is the marginal intersection and the witness demonstrates ordered feasibility at a point. The async test relaxes order as registered. For mixture rows the intersection is an enlarged set in the recentered coordinate. A nonempty result is inconclusive about the actual shared model. Boundary numbers are hundredths of w, last excluded then first compatible. [Independent pair check](pair_check.txt) uses annual subdivisions.
* [Spread plan](spread-plan.md) and [exact witnesses](spread.csv). For each laboratory budget and calendar delay, q_set gives possible ΔR plus local marine error before marine caps. Sigma_span bounds variation under a shared standardized perturbation. The last columns give feasible ages, error and cap. The independent checker substitutes all values into the original inequalities.
