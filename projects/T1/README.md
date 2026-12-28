# T1 • Conditional bicycle relocation bounds

[Methods note](draft.md) · [Main registration](protocol.md) · [Follow-up](lp-plan.md) · [Proof](compression.md) · [Search record](sources.md) · [Independent review](review.md)

With instantaneous travel, 20 bicycle spaces and 120 handlings per hour, the June 2018 Chicago panel forces at least 544 exception units for one truck. The continuous hourly model attains that value. The registered 916-unit budget defeats the exclusion. None of these models establishes actual route feasibility.

## Offline replay

From this directory, Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and matplotlib 3.10.8. No random sampling. The LP runs through SciPy HiGHS. Exact objective enclosures are recomputed from rounded prices and multipliers. Different solvers may select alternative price vectors. Figure bytes may vary with fonts.

```sh
sha256sum -c SHA256SUMS
python3 -B bound.py > results.txt
python3 -B dual.py > dual.txt
python3 -B backward.py > backward.txt
python3 -B price_check.py > price_check.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

- [net.csv](net.csv) has retained ID, capacity and hourly returns minus starts for the 720 local hours from June 1 at midnight. [city.csv](city.csv) gives city and retained totals. [stations.csv](stations.csv) records the contemporaneous capacity and position checks. No rider details or bike inventory data are needed.
- [certificates.csv](certificates.csv) reports minimum exceptions under the month-only, best single interval, disjoint handling-only and disjoint combined tests. Stop at the first zero requirement by monotonicity. [witness.csv](witness.csv) records positive primary windows with exclusive ends. [minima.csv](minima.csv) gives the first fleet size surviving the combined test by budget, in basis points of the citywide endpoint count, rounded down to integer exception units.
- [dual.txt](dual.txt) gives station capacity percent, hourly handling cap, floating objective, certified lower and upper numerators with denominator one million. [prices.csv](prices.csv) stores signed truck and nonnegative handling price numerators. Independent checks in [backward.txt](backward.txt) and [price_check.txt](price_check.txt) use different recurrences. The latter confirms the supplied lower bounds. The upper certification is in dual.py.

## Data provenance and optional retrieval

City of Chicago Data Portal, [trip metadata](https://data.cityofchicago.org/api/views/fg6s-gzvg.json) and [historical stations](https://data.cityofchicago.org/api/views/eq45-8inv.json), queried 2026-12-28 UTC. [Queries](queries.csv) contains grouped public API URLs, response row counts and SHA-256 of returned CSV bytes. In a fresh directory with `retrieve.py` run `python3 -B retrieve.py` with curl and network access to regenerate the four inputs. Responses are cached under scratch/ and omitted from distribution. Compare generated files with the manifest. Revisions or API formatting can change file hashes.

Only research summaries and net calculations are archived. The City metadata identify governing conditions as “See Terms of Use”. [City terms link](https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html) was inaccessible here. Consult the source before redistribution. No operator archive or individual trip data included, no affiliation or endorsement implied.
