# P2 • Shared wavelength drift versus independent channel uncertainty

The [primary prediction](protocol.md) failed. Independent shifts added no wrong labels at the correct shared-template tolerance on twelve unblended queries. [Transfer mixtures](transfer-plan.md) showed ranking reversals even on anhydrous and neutral controls. A [separate grid check](bounds-plan.md) showed sensitivity to the allowed gain and baseline. These are synthetic interventions on measured library records. No operational sensor calibration is implied.

[Research note](manuscript.md) · [Figure](figure.svg) · [Independent review](review.md) · [Sources, data rights and search limitations](sources.md)

## Offline reproduction

Run from a copy of this directory. Commands overwrite outputs. Tested with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. No random draws. The original verification files may be checked immediately with the standard library.

```sh
sha256sum -c inputs.sha256
python3 -B verify.py > verified.csv
for w in witness gypsum reversal
do
    python3 -B certificate.py "$w" > "$w.txt"
done
```

Full analysis and independent checks, taking several minutes on a CPU, follow below. The comma-separated input records give role, label, specimen and reflectance at nominal integer wavelengths 2094–2406 nm inclusive.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B analyze.py > results.txt
python3 -B game.py > game.csv
python3 -B match.py
python3 -B transfer.py > lengths.txt
python3 -B blend_game.py > blend_game.csv
python3 -B blend_match.py
python3 -B bounds.py > bounds.txt
python3 -B figure.py > figure.svg
python3 -B verify.py > verified.csv
for w in witness gypsum reversal
do
    python3 -B certificate.py "$w" > "$w.txt"
done
```

The primary [pair scores](pairs.csv) and [query diagnostics](queries.csv) include each sensitivity scenario. Query columns record true score, minimum wrong minus true score, hit, true acceptance at 0.02 and number of wrong labels accepted at 0.02 per model. [Counts](results.txt) give queries with additions and the subset originally unique. [Transfer grid](grid.csv) uses D for diopside and A for actinolite. [All-label fits](ranks.csv) provide scores at selected mixtures. [Bounds diagnostic](bounds.txt) lists original, transformed and common reversing grid counts.

## Certificates

For LP inequalities Mv≤r, cost eᵀv and box limits, any z≤0 gives a lower bound zᵀr + min over the box of (e−Mᵀz)ᵀv. The signed wavelength rows are followed by the gain-times-fraction inequality. Error is bounded above by four, safely above an attainable error for the retained records. The three JSON witnesses hold primal parameters and sparse dual weights per cell. The checker uses exact fractions to recompute lower bounds and feasible errors. It writes the independent alternative's required shifts to each corresponding shifts CSV.

[Interval endpoints](spans.csv) are on a grid with denominator 25,600, recovered by rounding the printed endpoints times 25,600. The compressed supports file stores contaminant, endpoint numerator, candidate, segment index (12 denotes independent), four primal parameters and alternating row indices and nonpositive dual multipliers. Parameters and multipliers are rounded after multiplying by 10¹¹. The verifier clips parameters to feasibility, recomputes errors and checks both ends of each affine support with integer arithmetic. Its [output](verified.csv) gives lower and upper reversing lengths as numerators over 25,600. Unknown leaves contribute only to the upper numerator. See the [research note](manuscript.md) for the interpolation argument. These are conditional arithmetic certificates. They do not bound measurement uncertainty.

## Optional source rebuild

USGS library v7, Kokaly et al. 2017, accessed 2026-12-28 UTC. [DataCite](https://api.datacite.org/dois/10.5066/F7RR1WDJ) lists CC0. A pinned mirror supplied the ASCII records after the ScienceBase site returned HTTP 403. See [provenance](sources.md), [primary selection](selection.csv) and [transfer selection](transfer.csv). Different specimen IDs do not guarantee material independence.

```sh
CACHE=$(mktemp -d)
python3 -B retrieve.py "$CACHE"
python3 -B retrieve.py "$CACHE" transfer
sha256sum -c inputs.sha256
```

The fresh-directory replay from cached originals reproduced every generated data file, witness, verification table and figure byte for byte. Different LP versions can choose alternate optimal witnesses. Check scores and certificate inequalities in that case.
