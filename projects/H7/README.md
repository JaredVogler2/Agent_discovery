# H7 • Repeat-use counts from daily totals

[Methods note and proof](draft.md) · [Registration](protocol.md) · [Independent review](review.md) · [Searches and prior work](sources.md)

A priority order attains all optimal cumulative stay counts at once. Reassigning two labels through shifted cumulative paths realizes every less concentrated integer partition. The resulting repeat-count formula matched every tested case over six days and up to six stays, including infeasible total user counts. These are logical possibilities under exact synthetic margins. No patient data were used.

## Reproduction

Python 3.12.14, standard library only. Run in this directory with assertions enabled. All enumerations are deterministic. The compressed file has zero timestamp and its byte digest can depend on the Python and zlib versions.

```sh
python3 -B generate.py
python3 -B test.py
python3 -B figure.py
python3 -B lead_check.py > lead_check.txt
sha256sum -c SHA256SUMS
```

* [Synthetic records](raw.csv.gz) contain one row per distinct gap, starts, ends and count partition. Preserve digit strings including leading zeros. Starts cover t=0,…,5 and ends t=1,…,6. Each count digit is one user's number of stays in descending order. The finite domain keeps each entry single-digit.
* [Results](results.csv) use margins for the F and partition comparisons, and margin-P combinations for repeat-set comparisons. The feasible suffix restricts to realizable P. The FIFO columns plug the oldest-start pairing's F into the same checks. The no-gap columns use g=0 for all records. The tighter columns compare against the bare arithmetic range.
* [Examples](examples.csv) give the first mismatch per gap and comparator. P=0 denotes a full F vector comparison, starting at k=0. The [figure](figure.svg) draws the first gap-zero repeat mismatch.
* [Independent transcript](lead_check.txt) reports coverage and discrepancies by total stays and gap. The [review](review.md) describes its alternative construction.
