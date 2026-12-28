# V3 · Monthly heat-rate alarms and feasible unit assignments

[Primary protocol](protocol.md) · [Follow-up plan](residual-plan.md) · [Research note](draft.md) · [Independent checks](review.md) · [Searches and sources](sources.md)

No qualified month breached the primary upper heat bound. In a secondary test, monthly fits at one plant were individually exact yet required a minimum of approximately 3.290% error with a common residual pair. Three months give a direct certificate. Neither result establishes the physical condition of a plant.

## Data attribution

Catalyst Cooperative, [Public Utility Data Liberation Project](https://catalyst.coop/pudl/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), based on US EPA CEMS and US EIA records. Modified by selecting West Virginia records, fields and years, converting timestamps to fixed standard time, serializing as CSV and producing summaries and analyses. Retain attribution and note modifications on reuse. See [source details](sources.md).

## Offline replay

Tested on Python 3.12.14, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and Matplotlib 3.10.8. No random draws. Keep assertions enabled. From here run

```sh
python3 -B prepare.py train > calibration.txt
python3 -B audit_train.py > audit_train.txt
python3 -B prepare.py test
python3 -B score.py > results.txt
python3 -B independent.py > independent.txt
python3 -B residual.py > residual.txt
python3 -B dual.py > dual.txt
python3 -B three_months.py > three_months.txt
MPLCONFIGDIR=/tmp/v3-plot XDG_CACHE_HOME=/tmp/v3-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

Alternate platforms can vary in trailing decimals, nonunique LP witnesses or figure rendering. For a fresh source acquisition in a separate copy use curl and PyArrow 20.0.0 with `python3 -B fetch.py` before replay. Alternatively use `uv run --no-project --with pyarrow==20.0.0 python -B fetch.py`. This downloads roughly 400 MB and uses a sparse temporary file with logical size 4.88 GB. HTTP If-Match on the EPA object requires the original ETag. A changed stable release requires a separate analysis or retrieval of the corresponding archival copy. Preserve these extracts to reproduce the registered study. [Sources](sources.csv) and [byte ranges](ranges.csv) identify exact source hashes.

## Files

- [Hourly observations](hourly.csv.gz), [EIA plant fuel and generation](eia.csv) and [crosswalk](crosswalk.csv) are the input tables. Stamp is YYYYMMDDHH at UTC−5. Heat is in MMBtu, energy in MWh, load in MW. EIA net generation is distinct from EPA gross generation. Missing EIA contributions are skipped in sums.
- [Panel eligibility](panel.csv) and [unit links](links.csv) capture structural selection. [Train](train.csv) and [test](test.csv) are monthly unit summaries with flags and exception counts. [Model](model.csv) contains frozen coefficients and pooled calibration totals. [Audit](audit_train.txt) checks the calibration from hourly data.
- [Monthly bounds](bounds.csv) includes the complete panel. A positive variant margin larger than 10⁻⁸ is a crossing. Empty fields mark unsupported values. [Results](results.txt) and [independent output](independent.txt) concern qualified months.
- [Normal observations aggregated by month](normal.csv) omit zero-count rows. [Historical residual ranges](intercepts.csv) define the post-primary comparison. [Monthly witnesses](witnesses.csv) give the interpolation fraction from lower to upper for each unit. [Shared coefficients](constant.csv) follow the same unit order within plant as intercepts. Errors are fractions of monthly normal heat. [Fuel comparison](ledger.csv) includes whole plant-years. [Dual](dual.txt) and [three-month audit](three_months.txt) check the common-vector findings.
