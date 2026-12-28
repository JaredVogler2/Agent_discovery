# AB3 • Can a rain gauge resolve an erosivity ranking?

**Every pair can fit while the record fails.** In 20 eligible Jülich days a two-sided class correction requires 18.0311% tolerance for the worst pair and 21.0033% for one common fit. This is a conditional incompatibility. The separate loss-only model at 10% already fails on five individual days. Simulations show ranking gains and failures under changing losses.

[Methods draft and figure](manuscript.md) · [Proof](proof.md) · [Search log](sources.md) · [Independent review](review.md)

The [simulation](protocol.md), [field transfer](field-plan.md) and [post-primary pooled diagnostic](pool-plan.md) were registered separately at 4c15ff2, 7ca5801 and 926e8b3. The latter reuses the field observations and includes predictions informed by them.

## Reproduction

Use Python 3.12.14 in this directory. Use a dedicated cache directory containing only the manifest files. With an empty cache the retrieval requires network access. With the same files cached the run is offline. The first three analysis steps and witness check can be run offline without any field data.

```sh
python3 -m venv /tmp/ab3-venv
. /tmp/ab3-venv/bin/activate
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 XDG_CACHE_HOME=/tmp/ab3cache MPLCONFIGDIR=/tmp/ab3mpl
python -B generate.py
python -B independent.py
python -B sim.py > sim.txt
python -B witness.py > witness.txt
python -B retrieve.py /tmp/ab3nc
python -B field.py /tmp/ab3nc > field.txt
python -B field_check.py /tmp/ab3nc
python -B certificate.py > certificate.txt
python -B pool.py /tmp/ab3nc > pool.txt
python -B figure.py
```

Confirm retrieval prints 180 verified out of 180 before running the field analysis. A changed product version requires its own assessment. If a file has disappeared, use the persistent identifier in [cloudnet.csv](cloudnet.csv) and verify its SHA-256. Removing the manifest triggers a fresh query for the newest versions, which may change the study. The independent check verifies the original file set. Numerical last digits and figure rendering may vary across platforms.

* [generate.py](generate.py) saves inputs.npz with 1,000 pairs of true and observed depths (mm per 5 minutes in three bands), total gauges and stable multipliers. Seed 42681. [independent.py](independent.py) works in the original three variables and writes independent.csv. [sim.py](sim.py) invokes [edge.py](edge.py), checks all primary endpoints against that file, tests nesting, and probes the first 50 pairs on a 17³ grid. [stable.csv](stable.csv) and [variable.csv](variable.csv) are indexed from zero. [sim.txt](sim.txt) reports interval misses among feasible cases and wrong strict decisions separately. [witness.py](witness.py) yields [exact example ratios](witness.txt).
* [retrieve.py](retrieve.py) obtains hashed source files. [field.py](field.py) writes [days.csv](days.csv), the pair tables and [field.txt](field.txt). In field_F_S_W.csv, F is the velocity-filter percentage, S is 100 for loss only and 67 for two-sided (exact scale 2/3), W is gauge percentage. Column names i/s denote independent/shared, 0 denotes ungauged, nonzero numbers are tolerance percentages and l/h give lower/upper ratios. Empty bounds indicate infeasibility. Raw and scaled use all-ones and separate gauge-matching multipliers.
* [field_check.py](field_check.py) independently reads the files and writes [class depths](field_check.csv) for [certificate.py](certificate.py). Its [rational check](certificate.txt) uses rounded measurements only. [pool.py](pool.py) rereads spectra and produces [pool.csv](pool.csv) and [pool.txt](pool.txt). [figure.py](figure.py) recreates [Figure 1](diagnostic.png).

## Provenance and terms

We acknowledge ACTRIS Cloudnet, the Jülich Observatory for Cloud Evolution (JOYCE) and the teams operating the [OTT HydroMet Pluvio2](https://hdl.handle.net/21.12132/3.49ca09deca9a4e3e) and [Parsivel2](https://hdl.handle.net/21.12132/3.2a1ca46ed70c4929). Accessed 2026-12-28 UTC. Every source PID, version where available, retrieval URL and hash is in the manifest. Level 0–2 data are covered by [ACTRIS policy](https://data.actris.eu/data-policy) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with legacy exceptions in that policy. No license attribute was found in the two schema samples. No original NetCDF files are redistributed. Derived tables use filtered classes, spherical volumes, aggregated energy, daily differences and modeled bounds. Retain this attribution and consult the applicable terms before further reuse. Simulations and analysis scripts were generated in this project. No product endorsement or individual authorship is implied.
