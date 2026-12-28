# S3 • Apparent timing under a fixed spatial mask

[Registered tests](protocol.md) · [Methods note and figure](draft.md) · [Source search](sources.md) · [Independent enumeration](independent.txt)

134 of 2,489 balanced center-present masks reverse the sign of the peak lag across the six-width test with ≥0.5% relative separation. The strongest example passes an exact continuous sign test. Four of 89 measured masks pass the discrete test with synthetic signals, all four with nonzero longitudinal centroid. No direct ocean timing claim.

## Reproduce offline

From this directory, tested on Python 3.12.14, NumPy 2.3.5, matplotlib 3.10.8. No randomization. The certificate and independent check use only Python standard library.

```sh
sha256sum -c SHA256SUMS
python3 -B score.py > scores.txt
python3 -B certificate.py > certificate.txt
python3 -B independent.py > independent.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

Floating displays and figure bytes may depend on libraries and fonts. [Primary rows](primary.csv) and [stress rows](stress.csv) list count, unnormalized first moment, center column occupancy, mirror symmetry, integer lags and relative margins in registered order, strongest pair margin (zero without a unique reversal), and associated z values. [Summary](scores.txt) includes all controls. In the continuous check the columns after the relative margin are inverse step, witness lag, score, opposite upper bound and difference. [Exact certificate](certificate.txt) rows give z numerator and denominator, witness numerator and denominator, score lower and opposite upper numerators and common denominator. The lead checked the primary and stress counts by a separate [implementation](independent.py).

## Optional source replay

Run `python3 -B fetch.py` (requires curl and network) then `sha256sum -c SHA256SUMS`. This overwrites inputs.csv and masks.csv. Preserve originals for comparison if the archive changes. No fallback used. [Input log](inputs.csv) records the retrieval URLs, SHA-256 per response and grid vectors on 2026-12-28 UTC. [Masks](masks.csv) retain row-major 9×17 finite flags as 153 characters, west to east within north-to-south rows. Read as strings with leading zeros. No temperature magnitudes retained.

[NOAA NMFS SWFSC ERD / NASA GSFC OBPG](https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1dayR20190.das), Aqua MODIS SST, near-real-time daily masked R2019.0. Metadata permit free use and redistribution, disclaim warranties and advise against legal use. This archive contains derived availability only. No rights or authorship determination for the methods note.
