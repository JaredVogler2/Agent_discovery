# N3 • Temperature channels at rain onset

[Methods note](draft.md) · [Identifiability](theory.md) · [Initial protocol](protocol.md) · [Calendar amendment](amendment.md) · [Development](development.md) · [Blind review](review.md) · [Sources](sources.md)

The original Gadsden calendar failed the precipitation requirement. On the amended calendar, the frozen rule localized 97/98 isolated synthetic cooling shifts on held-out Crossville rain backgrounds and flagged two matched common shifts. No actual wetting labels were available. The observed rain-versus-dry change is a different comparison.

## Offline replay

Python 3.12.14, NumPy 2.3.5 and matplotlib 3.10.8. Run in this directory. For seed disclosure order and procedural limits see the [commitment](seed-commitment.md) and [review](review.md). The public replay has a known key.

```sh
sha256sum -c SHA256SUMS
python3 -B predict.py calibrate
python3 -B audit_threshold.py > audit_threshold.txt
python3 -B regenerate.py
sha256sum -c challenge.sha256
python3 -B predict.py predict
sha256sum -c predictions.sha256
python3 -B independent.py > independent.txt
python3 -B evaluate.py > performance.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

The event tables use suffix 0 for Gadsden and 1 for Crossville. Each matched pair contains a rain row and a dry row. solar_sum3 is the sum of three five-minute mean readings in W/m². Divide by three for the matching mean. Fields t0 through t5 are the six consecutive five-minute readings, with t3 at the indicated UTC time and suffixes 1 through 3 for channels. Thresholds are multiplied by three for exact decimal comparisons. Key channel zero means common cooling. Prediction zero means no call. [Performance](performance.txt) columns are rule, background, year, count, correct locations, abstentions on isolated shifts, common calls. [Statistics](statistics.csv) includes paired bootstrap intervals. Reproduction of floating outputs and graphic bytes can depend on library and font versions.

## Source replay with network access

In a fresh copy, with curl, run the following before the offline commands. The script caches responses under scratch/ and logs each URL and SHA-256. If data are revised compare original hashes and preserve the archived version. The invalid original calendar intentionally produces no eligible events. The amended runs require both coverage and consistency checks.

```sh
python3 -B availability.py
python3 -B retrieve.py original > original.txt
python3 -B retrieve.py 0 > development.txt
python3 -B retrieve.py 1 > transfer.txt
sha256sum -c SHA256SUMS
```

[NOAA/NCEI USCRN](https://www.ncei.noaa.gov/products/land-based-station/us-climate-reference-network), public observation extracts accessed 2026-12-28 UTC. [Provenance, units and search limitations](sources.md). GSRN snapshot 20261101100001. The two station files and summaries are provided for research verification. No endorsement or separate rights to the original products asserted.
