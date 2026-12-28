# C1 • Which rounded Gini coefficients can a finite release support?

[Research note and proof](manuscript.md) · [Primary protocol](protocol.md) · [All-box extension](boxes-protocol.md) · [Independent review](review.md) · [Prior work](sources.md) · [Related questions](scout.md)

For fixed total and sorted nonnegative integer observations, adjacent attainable Gini numerators differ by at most 2(N−2) except at exact equality. The [note](manuscript.md) gives a reporting precision criterion, explicit counterexamples and a support algorithm.

## Reproduce

From repository root, on CPython 3.12.14 with assertions enabled and standard library only, run

```sh
cd projects/C1 && python3 -B sweep.py && python3 -B family.py && python3 -B boxes.py && python3 -B figure.py && sha256sum -c SHA256SUMS
```

This regenerates the data and SVG. Compare stdout with [sweep.txt](sweep.txt), [family.txt](family.txt) and [boxes.txt](boxes.txt). Gzip bytes can vary with the compression library. The [review](review.md) includes a separate check. No network calls, random seeds or third-party data are needed.

- [support.py](support.py) provides `support(n,total,bounds)`, where bounds maps 1-based ranks to inclusive integer prefix intervals. It returns a numerator bitset and a function producing a sorted sample or None. For example `bits, witness = support(18,122,{1:(2,3)})` gives `witness(98) is None`. A reported Gini requires checking its entire bin.
- [sweep.py](sweep.py) generates [raw.csv.gz](raw.csv.gz). Within each CSV row, ranks, reported share codes and attainable numerators are space-separated lists. Divide codes by resolution to obtain reported shares. Resolution zero denotes no release. Count each partition once.
- [family.py](family.py) generates [family.csv](family.csv) from the proof family. The first-entry interval runs from lo through b, and rejected flags a constructed unrestricted witness whose hundredth bin lies strictly between the first two constrained bins. Rows are analytical constructions with selected checks by a separate column recurrence.
- [boxes.py](boxes.py) tests tight cumulative boxes in a separate grid. [figure.py](figure.py) draws [Figure 1](figure.svg) from the independent column recurrence.

All samples are generated integer partitions. No personal information or external software is redistributed. No independent license grant is assumed.
