# AA1 · Distinguishing a drag exponent by matched sphere-density contrasts

[Research note](draft.md) · [Primary registration](protocol.md) · [Searches](sources.md) · [Independent review](review.md) · [Continuous follow-up](continuous-plan.md)

In a synthetic inverse model any three terminal-speed targets can be exactly confounded within 1% of a Newtonian exponent. The fixed quartet separates exponent changes of ±0.005 at the nominal error bound. A small speed-dependent model discrepancy can hide even ±0.01 changes. No liquid measurements, apparatus, downloads or random sampling are involved.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8 as tested. Keep assertions enabled. From this directory run

```sh
python3 -B design.py
python3 -B contrast.py > results.txt
python3 -B rational.py > rational.txt
python3 -B independent.py > independent.txt
python3 -B continuous.py > continuous.txt
MPLCONFIGDIR=/tmp/aa1-plot XDG_CACHE_HOME=/tmp/aa1-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

The LP solver can select different feasible witnesses across builds. Rational verification uses the actual stored coefficients. Renderer and font differences can change image hashes. The general numerical bounds and continuous extension use experimental mpmath interval arithmetic. The integer-power checks use standard-library fractions and do not depend on interval arithmetic.

- [Target speeds](targets.csv) are fractions of the reference speed. [Exponents](exponents.csv) are integers in thousandths.
- [Bounds and witnesses](bounds.csv) give minimum separation brackets in kg/m³, decisions for 0.003, 0.010 and 0.050 budgets, upper bounds for selected continuous-speed ambiguity checks, and feasible parameters c,A,L,e as fractions. In the discrepancy control, minimize the residual after allowing both curves their pointwise discrepancy budgets. A negative adjusted gap is clamped to zero. In early development a zero signed contrast in this overlap case triggered an assertion. The corrected implementation uses the trivial lower bound zero there.
- [Weights](weights.csv) are signed contrasts. Omitted positions have zero weight. Normalization is by sum of absolute values. [Grid output](results.txt) lists first crossings (a dash means no detection), numerical bracket width and support size.
- [Rational certificates](rational.txt), [independent reciprocal contrasts](independent.txt) and [continuous-exponent checks](continuous.txt) address different parts of the claim.
