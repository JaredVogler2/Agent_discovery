# J1 · Earthquake catalog rounding and modal-bin uncertainty

[Manuscript](manuscript.md) · [Primary protocol](protocol.md) · [Minimum reassignment plan](cost_protocol.md) · [Source log](sources.md) · [Independent assessment](review.md) · [Cost audit](cost-audit.md)

## Reproduction

From the repository root, CPython 3.12.14 standard library only

```sh
cd projects/J1
python3 -B study.py && python3 -B costs.py && python3 -B figure.py && sha256sum -c checksums.sha256
```

The simulation uses Python random.Random with seed 20261228. Recomputations use included event extracts. No network required. For independent checks in projects/J1, run `python3 -B independent_review.py` and `python3 -B cost_check.py`. The latter additionally uses NumPy 2.3.5 and SciPy 1.17.0 for a mixed-integer formulation.

|Archive|Meaning|
|---|---|
|[Event extract](inputs/events.csv) and [request log](inputs/requests.csv)|Original magnitude text, identifiers, coordinates, UTC timestamps, magnitude types, network codes, status and screening decisions. Query URLs, retrieval times and SHA-256 of each source response.|
|[Small checks](checks.csv)|Five fixed counts and four shared boundary counts, zero-based possible winners and two global choices.|
|[Simulation](simulations.csv)|One row per simulated catalog. Direct and stored histograms are index=count pairs with implicit zeros.|
|[Observed histograms](histograms.csv)|Counts by magnitude type, ambiguous counts, hundredth histogram and supported modes by week.|
|[Differences](differences.csv)|Exact first-week minus second-week sets and policy-specific differences. Ineligible rows retained.|
|[Minimum costs](costs.csv)|Per attainable difference, minimum downward boundary assignments and a witness. Token j=n moves n records to bin j from j+1. All other boundaries stay up.|
|[Independent costs](independent_costs.csv)|Independent verification by integer optimization.|

Modes, signed shifts, direct histogram keys and difference sets are in integer tenths of magnitude. Stored histogram keys are in integer hundredths. Event magnitudes use original decimal units. Space-delimited sets omit impossible values.

## Provenance and terms

Credit to U.S. Geological Survey, [ANSS Comprehensive Earthquake Catalog](https://earthquake.usgs.gov/data/comcat/) and contributing networks ci, nc, nn, us and ew. Accessed 2026-12-28 UTC using the [USGS FDSN service](https://earthquake.usgs.gov/fdsnws/event/1/). The [query parameters](protocol.md) fix space-time selections. Run `python3 -B retrieve.py new_snapshot` in this directory to retrieve a current extract. ComCat may revise historical records, and hashes of live replies need not match the archived snapshot.

[USGS copyright and credit policy](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) describes USGS-produced data as U.S. public domain and notes possible third-party rights. This project archives factual fields from public records. No maps, photographs, proprietary instruments or network software are included. No agency endorsement or separate license claim is implied.
