# N4 • EPA calendar changes and weekday contrasts

The [registered prediction](protocol.md) failed. The six-to-three-day change in weekday minus weekend PM₂.₅ had 0.994 times the matched random mean square in 2021–23 and 1.706 times in 2024. [Exploratory follow-up](dependence-plan.md) traced 86% of the 2024 net excess to two sites and quantified how shared calendar choices change network dispersion. These are same-record timing tests. Actual sampler transitions and pollution sources remain unknown.

[Research note and figure](manuscript.md) · [sources](sources.md) · [independent scoring](review.md) · [independent extraction and hour sensitivity](panel-review.md)

## Reproduce

CPython 3.12.14, NumPy 2.3.5, pandas 2.2.3 for the optional extraction audit. No random draws or seeds. Work from a copy of this directory since scripts regenerate outputs. The saved inputs suffice offline.

```sh
sha256sum -c inputs.sha256
export OPENBLAS_NUM_THREADS=1
python3 -B analyze.py development
python3 -B analyze.py holdout
python3 -B lead_check.py > lead_check.txt
python3 -B dependence.py > dependence.txt
python3 -B quality.py > county.txt
python3 -B figure.py > figure.svg
```

Each panel CSV.gz row gives year, site identifier, within-site parameter occurrence code, zero-based 42-day block j from Jan 1, then daily concentrations for offsets 0 to 41 within that block in µg/m³. Columns in the site outputs give contrasts D6, D3 and daily, D3 minus D6, its random benchmark mean square, strict sign flip and absolute change ≥1. Summary omit labels indicate state code or year and block. Episode removal uses the primary set of complete blocks. County CSV contains companion daily summary metadata for Sheridan County only. The dependence script also checks exact moments by enumeration. Differences in floating point libraries can affect trailing digits.

## Rebuild from source

This optional route retrieves annual ZIP files as needed and overwrites inputs and audit text files. EPA can update records. Preserve the original audit files and compare their ZIP hashes against the regenerated ones before comparing outputs. The independent extraction audit requires those fixed hashes. Then repeat the offline commands.

```sh
CACHE=$(mktemp -d)
python3 -B retrieve.py "$CACHE" development
python3 -B retrieve.py "$CACHE" holdout
python3 -B quality.py "$CACHE" > county.csv
sha256sum -c inputs.sha256 && python3 -B panel_check.py "$CACHE" > panel_check.txt
```

Source is [US EPA AirData](https://aqs.epa.gov/aqsweb/airdata/download_files.html), parameter 88101, local conditions, retrieved 2026-12-28 UTC. Retained factual public observations and station identifiers for scientific replication. No street addresses or agency logos included. [EPA notices](https://www.epa.gov/web-policies-and-procedures/epa-disclaimers) describe scientific reuse and possible individual restrictions. No dataset-specific redistribution license located, no relicensing or endorsement implied. The investigator regenerated extraction, scoring, secondary checks, figure and primary independent output in a separate empty directory from cached originals, matching files byte for byte. Lead review covered source selection separately.
