# Reproduction

Run the following in projects/G3b from a clean checkout. CPython 3.12.14 and Bash, standard library only, assertions enabled.

```bash
set -euo pipefail
python3 -B enumerate_gaps.py
python3 -B verify.py | diff -u results.txt -
python3 -B independent.py
python3 -B figure.py
```

The first command regenerates raw.csv from positive spacing compositions. Each row is one half-packing design. The columns small_gaps and large_gaps hold the two extremizing gap vectors in order of increasing maximum. The short columns consider only lags 0 through 2h−1. verify.py checks witnesses and generates binary.csv and motifs.csv. The former records all nonempty proper occupancy sets per length, the latter certifies two-point substitutions. independent.py uses separately generated necklaces. figure.py renders the illustrative complementary pair directly. No external data or code, random input or seeds. No license or authorship presumed.

Original SHA-256 values follow.

```
3449919068c39708a06118782404b2fd43e34d6a73488baaf4acc159bc171f1f  raw.csv
55808db5107e02f7bbce60a8c93acca487acb97126bf15172d503ba9a46ceea0  binary.csv
70d7db636bff252af325a9ecc0ea07438d5fbb52a835faa9740eec215f8b4966  motifs.csv
```
