# Sources, routes and prior work

All checks 2026-12-28 UTC. Metadata searches were limited to seven Crossref titles, ten arXiv hits, eight DataCite records and the first page of repository results per query. Abstracts and code were checked where noted. This finite search cannot establish priority.

## Data

The [NOAA Integrated Surface Database](https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database), [station metadata](https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv) and [ISD format document](https://www.ncei.noaa.gov/pub/data/noaa/isd-format-document.pdf) supply station IDs, routine METAR code FM-15 and wind field interpretation (positions 61–70). Degrees are wind from true north clockwise, WND type N means normal, 1 and 5 indicate passing all QC checks. The [AWS Open Data record](https://registry.opendata.aws/noaa-isd/) gives NOAA open data terms. These are filtered and transformed NOAA observations, without agency endorsement.

The NCEI global-hourly and ISD-Lite access paths redirected to S3 index pages, including for individual Boston HEAD requests. The [direct AWS object](https://noaa-global-hourly-pds.s3.amazonaws.com/2023/72509014739.csv) was available. All 24 AWS files were fetched from the same bucket. [2023](inputs/manifest.csv) and [2024](2024/inputs/manifest.csv) manifests give exact URLs, SHA-256, byte sizes, source row counts and successive exclusion counts. The field named invalid includes reports outside the study's bearing, speed or type criteria, including valid calm reports. Missing denotes UTC clock hours without a retained record, including filtered hours.

## Initial search

[Crossref](https://api.crossref.org/works) query.title terms

- prevailing wind direction modal sector calm missing observations bias wind rose low wind speed anemometer threshold
- wind rose bias calm low wind speeds resultant direction missing data censoring uncertainty
- directional statistics circular mean missing data bounded observations confidence region wind directions calms vector average
- wind direction wind rose sector frequencies resultant prevailing vector mode meteorology transport calm prevailing wind
- support function weighted assignment restricted histogram mode maximum projection concavity

[Truppi (1968)](https://openalex.org/W2055976694) already investigated discrepancies in calm frequency at neighboring U.S. airport stations in relation to starting speeds. [Applequist (2012)](https://doi.org/10.1175/JAMC-D-11-0193.1) treats directional bias in conventional wind roses and compares corrections. [OpenAlex](https://openalex.org/W2115724087) abstracts were checked in the repeat search. Publisher pages returned 403. Other leads included [sonic anemometer observations in low wind speed conditions](https://doi.org/10.1007/s10546-004-1984-4) and [determination of prevailing wind direction](https://doi.org/10.2475/ajs.s3-34.204.461). Neither calm reporting bias nor wind-rose binning problems are new.

- [arXiv](https://export.arxiv.org/api/query) all-field queries `"wind rose" AND "direction"`, `"wind" AND "calm" AND "direction"`, `"wind direction" AND "censored"` returned mainly applications and forecasting.
- [GitHub](https://api.github.com/search/repositories) `"wind rose" "calm"` empty. `windrose language:Python` found [python-windrose](https://github.com/python-windrose/windrose). The inspected [implementation](https://raw.githubusercontent.com/python-windrose/windrose/main/windrose/windrose.py) filters var > calm_limit and counts the rest separately, motivating a deliberate masking exercise.
- [DataCite](https://api.datacite.org/dois) `titles.title:"wind" AND "calm" AND "wind rose"` and `titles.title:"wind rose"` included [Freiburg measurements](https://doi.org/10.5281/zenodo.18976389) and [3D Wind Rose](https://doi.org/10.5281/zenodo.22802664).
- Google Patents xhr `"wind rose" "calm winds" "prevailing direction"`, `"wind speed" "direction" "calm" "anemometer"`, `"prevailing wind" "wind rose" "low wind"` returned HTTP 503.

## Rechecks during and after the analyses

Crossref queries

- uncertainty imprecise probability circular statistics circular data missing observations resultant length wind partial identification
- parametric assignment convex resource allocation partition matroids weighted matching quotas polymatroid
- estimating wind direction prevailing resultants modal sector wind frequency disagreement resultant vector missing data calm periods
- wind roses comparison wind direction averaging wind vector prevailing wind calms truncated low wind speed
- discrete concavity weighted plurality possible winner incomplete votes positional scoring greedy optimization resource allocation
- prevailing wind direction uncertainty prevailing wind direction resultant bias anemometer starting speed averaging
- wind rose discretization low speed wind vector averaging quantization low speed direction wind roses

Relevant mathematical neighbors include [M-convex functions](https://doi.org/10.1287/moor.24.1.95), [possible winners](https://arxiv.org/abs/0911.3492) from arXiv `"possible winner" AND "plurality"` and [exact robustness radius of positional scoring rules](https://doi.org/10.2139/ssrn.6926060) (Crossref title, individual metadata retry 429). The mode constraint is a plurality condition with incomplete observations. The target here is a continuous projection with ordered speed weights conditional on that winner. Concavity is also expected from relaxing a capacitated assignment with a count parameter. We claim no new general assignment method. The prefix proof provides a concrete formula and search for this restricted weighted case. [Prevailing surface wind direction](https://doi.org/10.1175/JCLI-D-18-0752.1) and [seasonal variation](https://doi.org/10.1002/wea.301) are topical leads, not treated as evidence for our bounds.

- arXiv `"wind rose" AND "missing"` empty. `"wind direction" AND "quantization"` returned a clustering paper and unrelated work.
- GitHub `"wind rose" "prevailing"` located [faceless2/anemometer](https://github.com/faceless2/anemometer), whose README describes a visualization widget. `"windrose" "calm"` returned no repository.
- DataCite `titles.title:"wind rose" AND "calm"` returned the earlier 3D Wind Rose tool. `titles.title:"wind" AND "wind rose" AND "resultant"` empty.
- [Google Patents](https://patents.google.com/) xhr queries `"wind" "resultant" "direction" "frequency distribution"`, `"wind speed" "prevailing direction" "wind rose"`, `"wind sector" "resultant" "direction" "wind rose"`, `"wind direction" "vector" "calm" "histogram"`, `"wind sectors" "wind rose" "direction"` and ordinary search `wind rose prevailing direction` returned 503. Justia Patents and FreePatentsOnline searches for the latter returned 403.

No exact match surfaced for the conditional projection formula together with the two-year masking comparison. The concept of storing quantized wind vectors is elementary. The comparison concerns which apparent angular changes the summaries exclude on the fixed panel. Specialist review is still needed, and patent coverage remains unresolved.
