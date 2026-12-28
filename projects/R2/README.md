# R2 · How many customers could experience two long outages?

[Manuscript](draft.md) · [Proof](proof.md) · [Independent review](review.md) · [Source and search log](sources.md)

The annual aggregates in this model tell little about the minimum share with repeated interruptions. They can exclude high rates of repeated **long** interruptions. Among 581 eligible EIA-861 utility-state reports for 2024, accounting for the two reported exclusions reduced the upper bound for two eight-hour outages by at least one percentage point in 105 rows compared with pooled frequency and duration. An exact finite solver handles empty cells and strict duration cutoffs. The model is a ledger without chronological or geographic constraints. Results do not estimate actual exposure.

## Reproduction

[Initial protocol](protocol.md) f3e1d9f and [finite follow-up](extension.md) 3d30613. Use a disposable copy here. Python 3.12.14, openpyxl 3.1.5 for retrieval, Matplotlib 3.10.8 for the figure, standard library for all other steps. No randomness. Keep assertions enabled.

~~~sh
# Optional refresh of bundled display inputs. Compare with hashes.txt.
python3 -B extract.py
# Or supply a local f8612024.zip as the sole argument.
python3 -B tiny.py > tiny.txt
python3 -B study.py > results.txt
python3 -B independent.py > independent.txt
python3 -B oracle.py > oracle.txt
python3 -B annual.py > annual.txt
python3 -B witnesses.py
MPLCONFIGDIR=/tmp/r2mpl python3 -B figure.py
~~~

- [input.csv](input.csv) contains displayed numeric data from the U.S. Energy Information Administration December 2025 workbook for 2024, source and reuse details [here](sources.md). Workbook rows are keys. D, F, A denote SAIDI, SAIFI and CAIDI. The suffixes noM and noL respectively exclude major days and supply losses. N counts metered accounts. Nonnumeric indicators in measurement fields become blanks.
- [audit.csv](audit.csv) gives screening status, ratio diagnostics and reconstructed interruption counts. [ledger.py](ledger.py) constructs witnesses for [study.py](study.py) and [tiny.py](tiny.py). [bounds.csv](bounds.csv) reports **accounts**, including the gain columns. Subscripts 0005 and 005 denote half-widths 0.0005 and 0.005. T is minutes. The attained column is one feasible witness. The [summary](results.txt) uses F for gains of at least five points over frequency and P for at least one over pooled. Nominal, tight and wide denote display assumptions. The initial exact count there indicates equality of the simple witness and the split bound.
- [sharp.py](sharp.py) is the exact solver. [exact.csv](exact.csv) stores optimal totals plus the count and excess-minute intersection of noM and noL. [annual.txt](annual.txt) counts cases by threshold, unit and amount the floored split cap exceeds the maximum. [oracle.py](oracle.py) checks tiny tables independently. [witnesses.py](witnesses.py) checks annual feasibility without the solver.

No outside code or images incorporated. No claim of physical schedule feasibility or patentability.
