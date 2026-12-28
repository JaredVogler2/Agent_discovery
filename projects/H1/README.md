# H1 • Aggregate rail transfer timing

[Research note and proof](manuscript.md) · [Protocol](protocol.md) · [Independent review](review.md) · [Sources](sources.md)

If each incoming group shares a first opportunity, the minimum number boarding late can rise by floor(d/2)(M−1) with unrestricted priority or (d−1)(M−1) under FIFO. Here d counts departures and M is the largest group. Both sharp examples are shown in [Figure 1](figure.svg).

## Reproduce

From repository root, CPython 3.12.14 with standard library and assertions enabled, run the following command.

```sh
cd projects/H1 && python3 -B verify.py && python3 -B review_check.py && python3 -B figure.py && sha256sum -c SHA256SUMS
```

[verify.py](verify.py) overwrites [raw.csv.gz](raw.csv.gz) and [families.csv](families.csv). Compare stdout with [results.txt](results.txt). [review_check.py](review_check.py) independently re-evaluates these tables. [figure.py](figure.py) draws the two d=6, M=4 cases. Gzip checksums refer to the tested compression build. There are no random seeds, external dependencies, network calls, personal records or imported datasets. No license grant is presumed.

Raw groups are space-separated entries l-u:n, encoding an inclusive one-based interval and positive size. B is the vector of observed boardings. The four minima cross individual versus shared readiness with free priority versus FIFO. Blank costs denote infeasibility. The local column is the nonconsecutive-boundary bound. In the families file both individual minima are zero by construction. The family column indicates the queue rule whose bound is targeted.
