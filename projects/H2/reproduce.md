# H2 reproduction

From a clean checkout in this folder, use Bash and CPython 3.12.14, standard library only. Assertions must remain enabled.

```bash
set -euo pipefail
python3 -B enumerate_traces.py
python3 -B check.py | diff -u results.txt -
sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3 -B
python3 -B check_continuous.py | diff -u continuous.txt -
python3 -B test_fast.py | diff -u fast.txt -
python3 -B figure.py
```

- The primary generator regenerates raw.csv.gz, one row per feasible signed profile. Bit i of each location mask means bin i can contain the corresponding extremum, counting shared boundaries on both sides. Witness strings use C for charge, I for idle and D for discharge. The checker also covers every omitted infeasible profile. The independent review uses a separate count calculation.
- The continuous checker regenerates continuous.csv. Design numbers index the two schedules in extension-protocol.md. Blank capacity fields indicate infeasibility. The fast solver check regenerates fractional.csv from fast-protocol.md.
- The plot regenerates figure.svg using the disjoint witness pair from raw.csv.gz.

SHA-256 checksums of the initial outputs follow. Compression bytes may vary by zlib.

```
fcfda80b0f88de7f02246f8ae52ad14ae7556e39a680816fda470fdaf7fed8ad  raw.csv.gz
824ea590c323e23ea095b02f08af3898afbbb53288f65f67b7b3c424b31d5e74  continuous.csv
c4dcf94b3668695dc7b0eff2c601a78fe3136db6c5ac409003b4b1436e9279e5  fractional.csv
```

No random inputs, external datasets or third-party code enter these tests. All evidence derives from specified schedules and exact numerical calculations. No grant of rights or license is presumed.
