# K1 • Timing offsets in hourly soil temperature

[Research note](manuscript.md) · [Registered plan](protocol.md) · [Sources](sources.md) · [Independent review](review.md) · [2025 follow-up](holdout/README.md)

We imposed relative shifts on deeper temperature measurements. The two-harmonic joint fit had lower absolute error than the phase-only fit, but more error recovering the incremental shift after subtraction of the unaltered estimate. It cannot diagnose real sensor faults here.

## Reproduce

From repository root with CPython 3.12.14 and [NumPy 2.3.5](requirements.txt) installed, run

```sh
cd projects/K1 && python3 -B analyze.py && python3 -B figure.py && sha256sum -c SHA256SUMS && python3 -B review_check.py
```

[analyze.py](analyze.py) regenerates numerical tables and prints the [expected summary](results.txt). [figure.py](figure.py) regenerates the [chart](figure.svg). [review_check.py](review_check.py) independently computes the results. Use assertions. SHA-256 checks are for the tested environment. Last digits can vary by linear algebra build. No stochastic draws or random seeds. NumPy uses a BSD license and is not bundled.

## Provenance

[inputs.csv.gz](inputs.csv.gz) contains selected original fields plus site code and local hour start from NOAA NCEI USCRN hourly02. Each of 32 station-year files contributes 3,553 hours including padding. These are public U.S. government factual observations. The [specification](https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/README.txt) does not specify a separate license. Credit NOAA NCEI and distinguish the deliberately shifted derivatives from official observations. No third-party software or station branding is included.

To refresh, use a separate copy of this directory and run `python3 -B retrieve.py /tmp/k1-noaa`. [retrieve.py](retrieve.py) downloads or reuses a local cache and overwrites inputs.csv.gz and manifest.csv. Compare annual source hashes to the archived [manifest](manifest.csv) before comparing results. A discrepancy can reflect later revisions. Hour-start timestamps are one hour earlier than the NOAA local standard time endpoint.

- [weeks.csv](weeks.csv) gives coverage, stratum, precipitation total, 5 cm moisture increase and original harmonic amplitudes. A small_ prefix denotes an amplitude exclusion. Week numbers start at 1 on May 1. Missing labels combine absent and invalid inputs.
- [calibration.csv](calibration.csv) contains 2021–22 station medians. Blank values indicate fewer than four usable dry weeks.
- [estimates.csv](estimates.csv) contains uncentered features and shift estimates in hours at shifts −1, 0 and +1. A positive shift delays the deeper signal.
- [station.csv](station.csv) gives metrics by station and [summary.csv](summary.csv) the equally weighted means among stations with ≥4 eligible weeks per stratum. max_abs is a maximum across all included observations. The rain_only label means sufficient rain without the specified measured moisture rise.
