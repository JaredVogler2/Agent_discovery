# K2 · Marginal ice extent from grouped concentrations

[Draft](draft.md) · [Protocol](protocol.md) · [Sources and novelty](sources.md) · [Independent review](review.md) · [Geometry audit](area-audit.md)

## Reproduction

From this folder with Python 3.13.5 and assertions enabled, the histogram analysis requires only the standard library.

```sh
python3 -B analyze.py > results.txt
python3 -B review_check.py
python3 -B figure.py
```

The first command rewrites levels.csv, changes.csv, summary.csv and results.txt. Integer masses have unit cells or km². S and T have units of percentage points times mass. Levels give feasible intervals by release. Changes take the second year minus first independently at each bracket width. The summary groups the two adjacent within-platform comparisons as controls. Its endpoint counts include both years for each contrast and thus repeat the middle dates across designs. Width sums are unnormalized upper minus lower totals. A touch includes zero at an endpoint. local_only counts strictly identified local changes without an identified global sign.

For full retrieval on Linux install pyproj 3.7.1 (PROJ 9.6.0) and system libnetcdf 4.9.3 with HDF5 support, then run the following before the commands above.

```sh
/usr/bin/python3 -B prepare.py > mask.txt
```

It checks downloaded files against checksums.csv, reads packed values via the NetCDF C interface and rewrites histograms.csv and checksums.csv. For a reusable cache substitute the following, and use that directory for both [geometry checks](area-audit.md).

```sh
mkdir -p /tmp/k2-cache
/usr/bin/python3 -B -c 'import prepare; prepare.generate(prepare.Path("/tmp/k2-cache"))' > mask.txt
/usr/bin/python3 -B area_check.py /tmp/k2-cache
/usr/bin/python3 -B area_check.py /tmp/k2-cache 8
```

The investigator reran extraction from the cached files, analysis, review and figure in a new temporary directory. Eight products matched byte for byte (mask, checksums, histograms, results, levels, changes, summary and SVG). No random draws. Expected SHA-256 for histograms.csv is `40b7a5083f5b040eaa4b9ba094e6bafc8faf7cb6c3b3710006706d9714234ff2`.

## Attribution and reuse

Meier, W. N., Fetterer, F., Windnagel, A. K., Stewart, J. S. & Stafford, T. (2026). [NOAA/NSIDC Climate Data Record of Passive Microwave Sea Ice Concentration](https://doi.org/10.7265/b18j-z797), G02202, Version 6. National Snow and Ice Data Center, Boulder, Colorado, USA. Both hemispheres, February, May, August and November 2006–2009, monthly files and ancillary grids. Accessed 2026-12-28. See [NSIDC policies](https://nsidc.org/data/data-policies). Public access verified. I found no explicit dataset-specific license on the landing page. The archive here contains derived histograms and retrieval instructions, with no original grids or third-party source code. No new license terms asserted.
