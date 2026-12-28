# K4 • Which star varies?

[Methods manuscript](manuscript.md) · [Sources and access](sources.md) · [Primary protocol](protocol.md) · [Coherence extension](drift-plan.md) · [Independent check and joint bound](review.md)

At quarter-pixel separation, arbitrary same-frequency pointing leaves a weak host signature across four synthetic quarters. Allow 1% variation in the nominal harmonic and the two explanations can coincide for all 288 empirical-template configurations with 0.0003 pixel of pointing motion per explanation. A 0.0001 pixel limit rules out that exact overlap throughout. These bounds concern synthetic signals on archived apertures. No stellar time series was analyzed.

## Replay

CPython 3.12.14 on Linux with [pinned packages](requirements.txt), no random draws. From this directory, use a writable cache outside the repository. To recompute the primary and both independent linear checks offline, skip calibrate.py, templates.py and drift.py. The figure can use the archived drift.csv. A full run needs MAST access for directory listings and any uncached FITS products. If the listings change, [files.csv](files.csv) identifies each URL and SHA-256 hash. Save the manifest before rebuilding. The two extraction scripts regenerate it and the templates.

```sh
python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
cache=/tmp/k4-cache
python3 -B calibrate.py "$cache"
python3 -B templates.py "$cache"
sha256sum -c inputs.sha256
python3 -B analyze.py > results.txt
python3 -B controls.py > controls.txt
python3 -B independent.py > independent.txt
python3 -B drift.py "$cache" > drift.txt
python3 -B overlap.py > overlap.txt
python3 -B figure.py
```

A new empty directory with scripts and inputs.sha256 reproduced all CSV, JSON, NPZ, TXT output and the PNG byte-for-byte using the cached FITS downloads and live directory listings. Numerical libraries, compression and rendering can change exact bytes across systems.

* geometry.json lists the eight masks, pixel coordinates and local sky matrices. responses.npz keys q0–q7 follow that order. Array axes are model (Gaussian, PRF, smoothed), distance (0.01, 0.02, 0.04, 0.125, 0.25, 0.5), angle (0 to 355 in steps of 5 degrees), host (minus, plus), selected pixel, component (flux, dx, dy).
* scores.csv uses m for whitened flux and first moments and p for all selected pixels. L is the RMS residual, known fixes pointing, reverse interchanges injected and rival host, independent frees each quarter’s amplitude. single_max, repeat_Q1, cond_max and null report largest single-quarter residual, repeated first quarter, maximum local design condition number and trivial same-host fit. See controls.txt for the separate jitter-only test.
* drift.csv includes projected ratio extrema, minimum relative tolerance eps, maximum shift magnitude in the registered witness and its linear RMS mismatches lin and pixel. baseline is coherent 0.001 L. exact and exact_pixel use numerical first-harmonic extraction and ratio is exact/baseline. drift.txt counts successes at the main tolerance, stricter amplitude, stricter shift, and nonlinear residual thresholds in that order. overlap.txt gives independent sharp threshold ranges.
