# H3 · Heatwave duration rankings across rolling reference periods

[Manuscript](manuscript.md) · [Primary plan](protocol.md) · [Replication plan](replication_protocol.md) · [Source log](sources.md) · [Independent review](review.md)

## Reproduce

From the repository root with CPython 3.12.14, standard library only

```sh
cd projects/H3
python3 -B study.py && python3 -B figure.py && sha256sum -c checksums.sha256
```

No stochastic seeds or network are needed for this command. The [independent verification](review.md) uses a separate calculation. All dates follow the station's reported calendar. Temperatures, including fractional quantiles, are in tenths of a degree Celsius. A negative number other than the missing sentinel −9999 can be valid.

|Files|Contents|
|---|---|
|[First inputs](inputs/days.csv), [second inputs](replication/days.csv)|Station, date, zero-based offset from June 1, TMAX, measurement/quality/source flags with underscore for blank, eligibility code. Only ok entries enter analysis.|
|[First quantiles](quantiles.csv), [second quantiles](replication_quantiles.csv)|By window start, calendar offset and pooling half-width. Type 7 is an exact fraction.|
|[First masks](masks.csv), [second masks](replication_masks.csv)|One 92-character binary mask per station, target year, method and window with count and maximum qualifying run.|
|[First comparisons](pairs.csv), [second comparisons](replication_pairs.csv)|Differences in order of increasing window start 1981 through 1991. Endpoint classification agree excludes hidden cases. Strict endpoint agreement in the manuscript adds them back.|
|[First requests](inputs/requests.csv), [second requests](replication/requests.csv)|Full station download URLs, source hashes and timestamps.|

Optional live retrieval in new directories from projects/H3

```sh
python3 -B retrieve.py first_update
python3 -B retrieve.py second_update second
diff inputs/days.csv first_update/days.csv
diff replication/days.csv second_update/days.csv
```

NOAA may revise records. The [separate CSV parser](source_check.py) cross-checks the same dates using the alternate NOAA station distribution. [First log](source_primary.csv) records a failed Salt Lake City download. [Second log](source_replication.csv) includes a successful retry plus the new panel. Across the successful checks, no eligibility or temperature differences appeared. This validates parsing within one source, not sensor accuracy.

## Data attribution and use

Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E. Gleason, and Tamara G. Houston (2012). [Global Historical Climatology Network – Daily, Version 3](https://doi.org/10.7289/V5D21VHZ). NOAA National Climatic Data Center. TMAX at sixteen US stations during May 25–September 7 in 1981–2020 and June–August in 2021–2025. Accessed 2026-12-28 UTC. The live [version file](https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-version.txt) reported 3.35-upd-2026122718. Also cite [Menne et al., An Overview of the Global Historical Climatology Network-Daily Database](https://doi.org/10.1175/JTECH-D-11-00103.1).

NOAA's [metadata](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC00861/html) specifies attribution and disclaims accuracy and completeness warranties. Users determine fitness for use. This extracted and screened subset is not an official NOAA analysis. No third-party code included or separate license asserted.
