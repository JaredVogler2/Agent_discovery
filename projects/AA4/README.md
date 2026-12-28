# AA4 • Matched tensile response, different geometric shear limits

[Manuscript](draft.md) · [Derivations](proof.md) · [Primary protocol](protocol.md) · [Recovery follow-up](recovery-plan.md) · [Design disclosure](disclosure.md) · [Sources](sources.md)

Two six-by-six cells in a constrained ribbon model have the same two entire extension curves, yet reach geometric limits at 32.95° and 40.49°. Only ratios 1.5 and 2 allow an exact discrepancy in the tested interval and design class under a specified spring law. The results are theoretical. No matched physical fabric was tested.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8. All enumerations are deterministic. Synthetic cells are generated here. The external image is excluded. Measured pixel spans, attribution and optional re-extraction instructions follow.

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B cells.py
python3 -B census.py
python3 -B independent.py > independent.txt
python3 -B validate.py > validation.txt
python3 -B rational.py
python3 -B certify.py > certify.txt
python3 -B photo.py > photo.txt
XDG_CACHE_HOME=/tmp/aa4cache MPLCONFIGDIR=/tmp/aa4mpl python3 -B figure.py
sha256sum -c checksums.txt
```

Optional re-extraction of the silhouette from [Barbagallo et al., figure 11](https://arxiv.org/abs/1604.04298) with Poppler 26.05.0, using temporary paths. Run in a copy to preserve archived values. Hashes of plots, compressed files and float strings may depend on local libraries.

```sh
curl -fsSL https://arxiv.org/pdf/1604.04298 -o /tmp/aa4ref.pdf
echo '36834542a9944c85fefe0db7fd911a114a13e900d46ac83a8c6665c7bbf2584e  /tmp/aa4ref.pdf' | sha256sum -c -
pdftoppm -f 14 -l 14 -singlefile -gray -r 110 /tmp/aa4ref.pdf /tmp/aa4page
python3 -B photo.py /tmp/aa4page.pgm
```

- [cells.txt.gz](cells.txt.gz) contains labeled cells as row-major strings. A one means the warp passes over the weft. Warp runs horizontally along row i, weft vertically along column j. Layout k,l puts broad ribbons at warp rows 0,k and weft columns 0,l.
- [layouts.csv](layouts.csv), [groups.csv.gz](groups.csv.gz) and [pair.csv](pair.csv) give layout totals, exact weighted groups and the selected maximum. The signature has three warp then three weft totals in narrow/narrow, mixed, broad/broad gap order. Raw weights are normalized by narrow width. The [independent census](independent.txt) assembles matching triples instead of extending four rows.
- [contact.py](contact.py) implements packing and transition roots. [stress.csv](stress.csv) labels active limits by number of broad ribbons in the crossed pair (q0,q1,q2) and the traveling ribbon (w0,w1). Maxima compare the two forces at identical nonzero strains, with the smaller as relative denominator. [validation.txt](validation.txt) records independent height and slope feasibility checks.
- [rational.csv](rational.csv) indexes reduced ratios, signature counts, raw switch histograms, numbers of signatures with multiple histograms and numbers with different limits. Signatures are multiplied by the ratio denominator. Uniform width collapses all gap classes. [certify.txt](certify.txt) checks angular comparisons by exact inequalities. [spans.csv](spans.csv) and [photo.txt](photo.txt) give the published photograph's pixel measurements and summary.
