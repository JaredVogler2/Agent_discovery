# G1a reproduction

Run in this directory with Bash and CPython 3.12.14 and assertions enabled. No third-party software or random seeds. To regenerate inputs from the public repository first run `python3 -B prepare.py`. It verifies the original file checksum and does not write individual records to disk. The main calculation below uses only included date frequency tables and can run offline.

```bash
set -euo pipefail
python3 -B field.py | diff -u results.txt -
python3 -B verify.py | diff -u tests.txt -
python3 -B figure.py
python3 -B offsets.py | diff -u offsets.txt -
```

- selection.csv records the annual counts before and after sequential filters. date_counts.csv lists counts for each distinct combination of four endpoint limits. masked.csv groups midpoint observations by schedule and first/last positive dates, with −1 for unseen. All dates count from June 1 at zero.
- annual.csv gives exact rational centroids. In shifts.csv values are changes from old year to new year. Source columns describe uncertain calendar endpoints, weighted columns visit estimates under the same source model, tight columns masked-only contiguous identification and loose columns arbitrary unvisited head-day activity. summary.csv counts the binary flags for each ordered schedule pair. See protocol.md for definitions.
- verify.py exhausts the small calendars, runs independent_review.py and compares the annual results to that independent implementation. offsets.py is the separate lead follow-up. The figure shows the single primary reversal. No raw identifiers or notes are redistributed. No upstream license grant presumed. See sources.md for the pinned source URL and SHA-256.

Committed input checksums (SHA-256) follow.

```
9a3f6f280e01c30ca36cb155a198cbcb1c0c33a9c8bb81ece28f4aacaf2e343b  date_counts.csv
018ec7f6c6b3c2172138adc46e1dd5564a6e6c0acb3ef201883a2a753b16edfe  masked.csv
af480123090b2e2c1641cfa28097faf1f0449c0abe06ceb73d790adcdd916ffa  selection.csv
```
