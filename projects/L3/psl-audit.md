# Filling the archive gap • 2026-12-28 UTC

The [registered transects](protocol.md) require complete daily coverage. The CoastWatch time coordinate omitted 1,177 dates in 1992–98, by year 41, 203, 227, 195, 196, 189 and 126. It also omitted two dates in 2021 and one in 2022. Instead of constructing temperatures for those dates, use entire blocks from NOAA's other distributions. [NCEI product documentation](https://www.ncei.noaa.gov/products/optimum-interpolation-sst) specifies that SST and SST anomalies through December 2015 are unchanged between v2 and v2.1. Only SST is used. The [PSL series](https://psl.noaa.gov/data/gridded/data.noaa.oisst.v2.highres.html) has an earlier version label in its metadata history. We compare available overlapping dates and require agreement at the recorded hundredth of a degree.

## Rebuild the alternative extracts

Use Python 3.12 with netCDF4 1.7.6, cftime and NumPy. From this directory, with about 4 GB of free cache space for the seven annual files, run

```sh
python3 -B psl_fetch.py /tmp/l3psl
python3 -B psl_extract.py /tmp/l3psl
python3 -B ncei_check.py /tmp/l3ncei
```

The historical script verifies coordinates and dates, validates grid precision, and stores signed integer hundredths. The date key is the analysis date. PSL indexes days at 00 UTC and ERDDAP at 12 UTC. This does not combine hourly samples. The NCEI endpoint for the later years reports native longitude 0–360. It labels the product v02r01 in [its metadata](https://www.ncei.noaa.gov/erddap/info/ncdc_oisst_v2_avhrr_by_time_zlev_lat_lon/index.csv). The extraction verifies every requested coordinate, date, time and floating-point residual before storing original response bytes. Full data requests are public and require no key.
