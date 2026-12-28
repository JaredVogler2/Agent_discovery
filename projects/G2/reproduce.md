# Reproducing the G2 exposure study

From this directory, in a clean checkout, run the following block with Bash and CPython 3.12.14. All dependencies are standard library. Use ordinary interpreter mode so assertions are enabled.

```bash
set -euo pipefail
python3 -B study.py
python3 -B summarize.py | diff -u results.txt -
sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3 -B
python3 -B figure.py
python3 -B horizon.py | diff -u horizon.txt -
```

The first command regenerates evidence.csv.gz. Its original SHA-256 was `66983b44156e60e0520fd81c8ff4dfb8951946db2400a81f784c45b462286896`. Compression bytes may depend on zlib. The second checks counts, disagreement, controls and the two directions of nonconstant alias switching. The third rechecks all labels by centered moments, along with uniqueness, coverage and transitions. The fourth draws the post-grid analytical examples. See the separate [horizon protocol](horizon-protocol.md) for the lead's extension.

Each CSV row is an exact calculation on a design from [protocol.md](protocol.md). Mask bit w enables start w. Fields p,q are trial periods, i,j the corresponding phases, d transit duration, e exposure, all in ticks. D denotes distinguishable, F two constant records and A a nonconstant affine alias. The last flag records whether every grouped value set is a singleton. No external data, stochastic inputs or third-party code were incorporated. No new license is asserted. The repository's applicable terms govern the original materials.
