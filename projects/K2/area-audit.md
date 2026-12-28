# Area check • 2026-12-28 UTC

The [registered check](area-plan.md) tested the effect of joining inverse-projected grid corners with geodesics. Both forecasts held. Across 66,935 northern and 83,019 southern cells, maximum relative discrepancies from the unrounded center approximation were below 1.3 × 10⁻¹⁰. No cell changed rounded weight. Consequently all 744 distinct interval comparisons and all 24 observed change signs agreed. This close match concerns two approximations using the same projection. Grid edges projected back to the ellipsoid can curve away from geodesics.

Run `/usr/bin/python3 -B area_check.py /path/to/cache` here with pyproj 3.7.1 and libnetcdf, using an existing directory. Missing files are downloaded and all digests checked. The script verifies the [primary histograms](histograms.csv), reuses the primary interval solver and records [every comparison](area_comparison.csv) and the [summary](area_results.txt). Repeated aggregate-only and observed changes are included only once per year pair, hemisphere and month.

## Additional geometry control

The very small discrepancies motivated a second check before interpreting practical accuracy. Subdivide each projected edge into eight equal segments before inversion and join only successive points geodesically. Repeat the area and sign tests, predicting the same 0.01% tolerance and no sign changes, but at least one rounded cell weight change. This is an approximation to the actual projected boundary. Report any failures and keep the first audit intact.
