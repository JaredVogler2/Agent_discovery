# P3 • DC-coupled PV clipping recovery

The [research note](manuscript.md) gives sharp recovery bounds under a local charging model. At an assumed shared export cap equal to PV AC nameplate, 22 of 48 tightly DC-coupled 2025 rating sets allowed a ≥20% difference between optimal layouts. Five did at 90% of nameplate. The day, wiring and export limits are scenarios. Actual output was not observed.

[Primary plan](protocol.md) · [Independent cut plan](cut-plan.md) and [proof](cut.md) · [Exploratory cap plan](cap-plan.md) · [Data and prior work](sources.md) · [Figure](figure.svg)

## Reproduction

Run in a copy of this directory because commands overwrite generated files. CPython 3.12.14, NumPy 2.3.5, SciPy 1.17.0, openpyxl 3.1.5 for optional extraction. No randomness. Offline reproduction uses the included [ratings](ratings.csv).

```sh
sha256sum -c inputs.sha256
export OPENBLAS_NUM_THREADS=1
python3 -B analyze.py
python3 -B summarize.py > summary.csv
python3 -B caps.py > caps.txt
python3 -B figure.py > figure.svg
python3 -B cut.py > cut.txt
python3 -B ratings_check.py > ratings_check.txt
python3 -B compare.py
```

The input columns after the identifiers and coupling type are PV AC and DC MW, battery nameplate, maximum charge and discharge MW, and energy MWh. [Synthetic rows](synthetic.csv) report the registered three-branch allocations. Charge, discharge and energy fields are ratios to M. The positive columns use the half-mean floor and transformed allocation. [Scenarios](scenarios.csv) report each cap ratio, mean density, lower, positive-floor lower and upper MWh and fractional gaps. The error column records the largest endpoint discrepancy or failed enclosure size, zero for inequalities satisfied exactly. [Summary](summary.csv) groups records by year, type and cap. [Exact cap sets](caps.csv) use fractional endpoints and standard interval notation. [Cut checks](cut.txt) and [rating checks](ratings_check.txt) use exact rational values. Independent verification uses the extracted ratings as given.

For a source rebuild in a fresh copy, the following downloads about 45 MB of public [US EIA-860 data](https://www.eia.gov/electricity/data/eia860/). Compare [hashes and exclusions](audit.txt) with the archived version, then rerun the offline route. EIA permits redistribution of public-domain government data. See [attribution and terms](sources.md). Only selected public ratings and equipment identifiers are stored.

```sh
CACHE=$(mktemp -d)
python3 -B extract.py "$CACHE"
sha256sum -c inputs.sha256
```

A fresh-directory replay from cached ZIPs reproduced the rating inputs, outputs and figure byte for byte. The LP cross-check met the registered tolerance. Numerical libraries may differ in trailing digits.

A [post hoc proof](interval.md) explains the interval shape for this solar profile and gives a counterexample under another profile. Run `python3 -B interval.py > interval.txt`.
