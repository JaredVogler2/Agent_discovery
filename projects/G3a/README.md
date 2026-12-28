# G3a · Annual dry spells under incomplete observation

[Study draft](manuscript.md) · [Primary protocol](protocol.md) · [Calendar sensitivity protocol](phase_protocol.md) · [Prior work](sources.md) · [Independent review](review.md) · [Source audit](source-audit.md)

## Reproduction

From the repository root on CPython 3.12.14 with standard library only, run

```sh
cd projects/G3a
python3 -B study.py && python3 -B phase.py && python3 -B figure.py && sha256sum -c checksums.sha256
```

The first command after changing directory checks exhaustive fixtures and generates the primary and four sensitivity designs. The second sweeps all 365 mask origins for two arrangements. The third summarizes the sweep and draws the figure. No random numbers, seeds or network access are needed. The [independent dynamic program](review.md) checks the original designs separately.

[years.csv](inputs/years.csv) contains a chronological string per accepted calendar year. Each character is 0 for zero precipitation or trace, 1 for 0.1 to 0.9 mm and 2 for at least 1 mm. Excluded years have no string. Their rejected day counts use the first applicable failure in the parser. [flags.csv](inputs/flags.csv) counts measurement, quality and source flag triples in all uniquely reported dates, with underscore indicating blank. [sources.csv](inputs/sources.csv) records each station file URL, snapshot hash and Last-Modified header.

In [annual.csv](annual.csv), wet counts wet days including those masked, k counts hidden wet days and truth denotes the complete-record value. The final columns specify zero-based hidden offsets to make wet in endpoint completions. Other hidden days are dry. [trends.csv](trends.csv) contains exact fractions in days per decade. Free means no count constraint and fixed means retained annual totals. Cross indicates both signs strictly attainable. [phases.csv](phases.csv) retains the exact fixed limits by calendar origin. [phase_summary.csv](phase_summary.csv) includes the contiguous-only subset of 356 starts. See [checksums](checksums.sha256).

To check a fresh NOAA snapshot from this directory, supply a new destination and compare processed inputs with the archived ones.

```sh
python3 retrieve.py new_snapshot
diff inputs/years.csv new_snapshot/years.csv
```

Source files can change as NOAA adds observations and revises historical records. A hash difference alone need not mean a changed input series. The [alternate CSV parser](source-audit.md) is a second live retrieval option.

## Data provenance and terms

Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E. Gleason, and Tamara G. Houston (2012). [Global Historical Climatology Network – Daily (GHCN-Daily), Version 3](https://doi.org/10.7289/V5D21VHZ). NOAA National Climatic Data Center. Six US airports, 1991–2020, accessed 2026-12-28 UTC. The [live version file](https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-version.txt) reported 3.35-upd-2026122718. Use the station hashes for precise snapshot identification. See also [Menne et al. (2012), An overview of the Global Historical Climatology Network-Daily Database](https://doi.org/10.1175/JTECH-D-11-00103.1).

NOAA [use and distribution constraints](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC00861/html) specify citations and disclaim warranties of accuracy, completeness and suitability. Users are responsible for their applications. Only derived categorical inputs and analyses are archived. No NOAA endorsement is implied. No third-party software bundled. No additional license is asserted for project code.

Run `python3 -B origin_audit.py` here to check every calendar-origin row using a separate local-subset enumeration. This post hoc verification used the known results and was performed by the lead.
