# O4 • How sample depth changes negative pointer-year synchrony

The [initial prediction](protocol.md) of a ≥25% peak in centered network coincidence at depth 12 failed in Arizona and New Mexico. The [separate transfer test](transfer-plan.md) in Colorado and Utah confirmed a smaller peak that became a trough under a strict tie rule. Averaging 11-series subsets left about 21% and 16% of the original RMS change there. This compares nested cohorts on fixed measurements. Actual drought, tree independence and historical shifts in monitoring remain untested.

[Methods note](manuscript.md) · [Figure](figure.svg) · [Search and dataset citations](sources.md) · [Independent review](review.md) · [Deterministic RMS plan](rms-plan.md) and [check](population.md)

## Offline reproduction

Run in a copy of this directory since outputs are overwritten. Tested with CPython 3.12.14 and NumPy 2.3.5. Each raw CSV row identifies a collection and series, then gives total ring widths in integer micrometres from 1896 through 1949. State codes az, nm, co and ut identify Arizona, New Mexico, Colorado and Utah.

```sh
sha256sum -c inputs.sha256
for state in az nm co ut
do
    python3 -B analyze.py "$state" > "$state-results.txt"
    python3 -B lead_check.py "$state" > "$state-lead.txt"
done
for state in co ut
do
    python3 -B smooth.py "$state" > "$state-smooth.txt"
done
python3 -B population.py > population.txt
python3 -B figure.py > figure.svg
```

State summary CSV files include marginal means, mean pairwise products, and average centered pairwise products. The last is C. Tests labeled omit remove the named collection or decade starting that year. For the raw growth ratio control the mean pairwise product is not a probability. The results transcripts give the inclusive and strict ratios, deletion checks and paired permutation diagnostics. NumPy default_rng seeds 4701 through 4704 follow the state order above with 5,000 draws each. Population results use deterministic counts and floating-point matrix operations, with possible differences in trailing digits across systems.

## Optional source rebuild

Source is [NOAA/WDS Paleoclimatology](https://www.ncei.noaa.gov/products/paleoclimatology/tree-ring), accessed 2026-12-28 UTC. [Primary](collections.txt) and [transfer](transfer-codes.txt) archive lists preserve the chosen codes. Each state metadata CSV records URLs, hashes, exclusion counts, contributor names and NOAA study pages. The corresponding sources CSV supplements these with dataset DOIs and original references. See [citations and use notes](sources.md). Metadata may change independently of observations. Run in a separate copy and compare hashes with the saved version.

```sh
CACHE=$(mktemp -d)
for state in az nm co ut
do
    python3 -B fetch.py "$CACHE" "$state"
    python3 -B extract.py "$CACHE" "$state"
done
python3 -B citations.py "$CACHE/metadata" az nm co ut
sha256sum -c inputs.sha256
```

Then run the offline commands. All 240 measurements and study citations were retrieved. An empty-directory reconstruction from cached files matched extraction, references, analytic summaries, independent primary checks and Monte Carlo outputs byte for byte.
