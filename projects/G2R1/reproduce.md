# G2R1 reproducibility

Use Bash and CPython 3.12.14 in this directory, standard library only. Assertions must be enabled. The last command executes the independent checker.

```bash
set -euo pipefail
python3 -B enumerate_sets.py
python3 -B check.py | diff -u results.txt -
python3 -B seasonal.py | diff -u seasonal.txt -
python3 -B figure.py
sed -n '/^```python$/,/^```$/p' review.md | sed '1d;$d' | python3 -B
```

- raw.csv includes all allocations. Early and late year indices are zero based, quarters is 4h, minimum is exact information per squared phase contrast at unit variance. check.py verifies attainment, allocation coverage, direct versus predicted scores and the post-grid switching inequality.
- seasonal.csv lists selected separation in days, information values and fractional gains over half-year spacing. Columns beginning with eccentric use the projected ellipse. Held columns score the originally selected circular separation under that ellipse. Bisection and floating point arithmetic may vary at the final decimals by platform. The protocol states tie tolerances.
- figure.svg derives from the two CSV files. No external code or observations used, no stochastic inputs. No additional license asserted. Original SHA-256 values follow.

```
e3e119e6c2528bff0a92f5fd5a35e5d6a69415bc78d433452a7f63a627414388  raw.csv
3a242d939ce89be3a7a1476f9b37b4c6a92ddd8b732490221c5ce803608f6ee6  seasonal.csv
```
