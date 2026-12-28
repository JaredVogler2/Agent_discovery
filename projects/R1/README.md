# R1 • Bridge deck rating intervals

The [registered prediction](protocol.md) failed. A proposed maintenance screen retained only 19 early Ohio records. In Pennsylvania the minimum discrepancy exceeded the forecast threshold and was sensitive to unreported inspection days. The [methods note](manuscript.md) includes a proof and [figure](figure.svg). The [precision controls](precision-plan.md) use the same records after initial results. They are diagnostics without independent confirmation. See [data terms and literature search](sources.md) and [review](review.md).

## Reproduction

CPython 3.12.14, standard library only, deterministic. Run in a working copy because generated files are overwritten.

```sh
sha256sum -c inputs.sha256
python3 -B screen.py
python3 -B analyze.py
python3 -B independent.py > independent.txt
python3 -B audit.py
python3 -B precision.py > precision.txt
python3 -B figure.py > figure.svg
```

The source rebuild is optional. Download approximately 310 MB of public FHWA National Bridge Inventory highway records, with identifiers used only during linkage. Keep original files outside the repository. Check [original hashes](files.csv) against the archived version for revisions. This stage precedes the offline commands above.

```sh
CACHE=$(mktemp -d)
python3 -B extract.py "$CACHE"
sha256sum -c inputs.sha256
```

A fresh-directory rerun from the cached original files reproduced every CSV, compressed panel, figure and output text file byte for byte. Platform gzip metadata can differ. The independent check starts at the anonymous panel.

## File map

* panel.csv.gz stores baseline-fair records by state, era, anonymous sequence number and release offset. Copies gives the number of exact matches. Attributes are blank unless unique. Read raw fixed-width codes as strings, including spaces and zeros. Fields after copies are NBI items 22, 27, 43A, 49, 58, 90, 91, 106, 107 and 108ABC.
* [Screen](screen.csv) counts sequential exclusions and kept records. Surface includes item 107. [Intervals](intervals.csv) use inclusive month endpoints with 61 denoting the tail. Alt drops alternate releases. Visit drops alternate distinct visits and keeps the last.
* [Profiles](profile.csv) show medians and proportions. [Contrasts](contrasts.csv) are later minus earlier crude detection CDFs by inspection month or release offset times 12. [Results](results.csv) lists overlap counts, cohort counts, month-60 lower and upper risks, exact and decimal minimum total variation D, maximum forced one-sided CDF gap, D/2 and the early witness set of months. Rows are proportions. [Independent reconstruction](independent.txt) covers the original and thinned screens.
* [Item 108 audit](changes.csv) lists changes within the loose sample by release. [Follow-up results](precision.txt) give counts and exact distances. Pennsylvania timing rows give baseline and follow-up phase radii in hundredths, exact D, decimal D, prefix gap and a witness on compressed endpoints in hundredths. The last two are post-derivation boundary checks.
