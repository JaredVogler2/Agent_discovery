# U3 • Which hires escape adjacent vacancy snapshots?

[Manuscript](draft.md) · [Proof](proof.md) · [Source log](sources.md) · [Independent review](review.md) · [Primary registration](protocol.md) · [Follow-up](followup.md)

Using revised BLS JOLTS industry levels for 2016–25, joint accounting raises a conditional minimum by at least five percentage points in three of 19 industries. Two retain 5% under the primary stress calculation. Neither threshold finds a qualifying industry in 2021–25. Allowing unrestricted hires outside the vacancy model removes all positive lower bounds. The enlarged timing model, hypothetical allowances and level perturbations describe conditional identification. They do not estimate actual employer behavior.

## Offline replay

Run here with Python 3.12.14. The main analysis and enumerations use only the standard library. Lead checks use SciPy 1.17.0 and NumPy 2.3.5. The chart uses Matplotlib 3.10.8. No random draws.

```sh
python3 -B tiny.py > tiny.txt
python3 -B study.py > study.txt
python3 -B stress.py > stress.txt
python3 -B direct.py > direct.txt
python3 -B normalized.py > normalized.txt
python3 -B compare.py
MPLCONFIGDIR=/tmp/u3mpl python3 -B figure.py
```

- [panel.csv](inputs/panel.csv) contains the BLS observations in persons and [manifest.csv](inputs/manifest.csv) identifies the source vintage. Code 000000 is the separate all-nonfarm comparator.
- [tiny.py](tiny.py) checks the [model](model.py) against every allowed assignment on the registered small grid. It groups identical effective quotas, tests each feasible budget including the nonbinding total, and tests historical slack 0,1,2 separately for feasibility.
- [study.py](study.py) produces [summary.csv](summary.csv) and [grid.csv](grid.csv) in persons. Summary fields pair each stress count with its conservative high denominator. Critical numerator and denominator give the uniform unmatched breakpoint, with the first maximizing run in scan order. In [study.txt](study.txt) numeric columns after each code give percentages for separate, joint, left only, total-only 10%, critical and conservative stress at 10% perturbation. Grid timing codes left, wk10, wk100 and both allow right access for zero hires, 10% or 100% when the month ends on a weekend, and all hires respectively. The repeated total_only10 column always uses a single total allowance. Apply the count columns to a specified withdrawal cap only where its feasibility flag equals one.
- [stress.py](stress.py) checks the variable denominator by integer enumeration and writes [stress.csv](stress.csv) with volume columns in **tenths of persons** and gains in percentage points. The last three flags compare against 5 points or 5% as appropriate. [compare.py](compare.py) checks both [direct](direct.py) and [normalized](normalized.py) outputs against the study results at their displayed precision. [Figure](bounds.png) labels abbreviate BLS industry names.
- [retrieve.py](retrieve.py) is optional. Running `python3 -B retrieve.py fresh` downloads and joins current BLS level files into a new directory. Compare manifests and panels before treating later files as the same vintage. The panel here is the frozen input. U.S. Bureau of Labor Statistics material is [public domain](https://www.bls.gov/bls/linksite.htm).
