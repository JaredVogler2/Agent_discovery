# Second source-format check • 2026-12-28 UTC

I checked the preregistered station identifiers against [NOAA station metadata](https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt) and separately retrieved the [GHCN daily CSV distribution](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/). This is a second representation of the same observations. It checks field offsets, flags, date handling, thresholds and file consistency. It does not independently validate precipitation measurements.

The [alternate parser](crosscheck.py) reads dates and PRCP_ATTRIBUTES rather than fixed-width positions. For every date it checks for one value, applies the registered quality and trace rules and derives the three categories. A year with any rejected date becomes an empty string. All 180 station-year entries agreed, including five excluded years. The 175 accepted station-years contain 63,923 categorized days. See the [CSV checksums and comparison](crosscheck.csv). Empty changed_years and error fields mean agreement. Dallas is Dallas FAA Airport, USW00013960.

Optional live check from the repository root with CPython 3.12.14 and network access

~~~sh
cd projects/G3a && python3 crosscheck.py
~~~

NOAA can revise records and append new years. File hashes may change without affecting 1991–2020. The local station experiment uses archived categories and does not require a fresh download.
