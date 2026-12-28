# AB1 • Late eclipse bead timings

[Research note](manuscript.md) · [Sources](sources.md) · [Independent review](review.md)

A common monotone camera response preserves equal signals. In the sharp-contact model with a half-bright edge, two unequal wedges leave a worst-case timing ambiguity of 0.2071 transition widths. Replacing one with a quadratic-width valley leaves 0.08158. The conventional **inflection** target behaves differently. Under the smoothness and shape assumptions here, finite late samples can hide almost a full width. A rounded bottom plus a wedge gives mathematical uniqueness from an exact continuum but poor stability. No real solar radius is estimated.

## Replay

[Primary registration](protocol.md) 450ac75 · [Inflection extension](inflection-plan.md) f3e1194. CPython 3.12.14 with [pinned packages](requirements.txt). Copy the Python files and design.csv into an empty folder or run here. All inputs are synthetic. No random draws or network requests.

~~~sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B test.py
python3 -B timing.py > timing.txt
python3 -B independent.py > independent.txt
python3 -B smooth.py > smooth.txt
python3 -B quadrature.py > quadrature.txt
python3 -B figure.py
~~~

* [Design](design.csv) gives area orders, contact shifts d and edge fractions η. [Witness](witness.csv) stores positions and probability masses for early world 0 and delayed world 1. Values are fractions at orders 2 and 3. [Grid](grid.csv) compares finite LP optima to predicted ceilings. Status 0 means optimal. Condition is the 2-norm condition number of the full equality matrix. [Gaps](gaps.csv) inverts the predicted bounds.
* [Crossings](crossings.csv) lists equal progress pairs and maximum direct verification errors. [Jitter](jitter.csv) gives first-channel half differences at fixed second-channel times. [Independent minors](independent.txt) summarize the endpoint check.
* [Density](density.csv) lists descending polynomial coefficients for the normalized intensity derivative on each piece. Indicator sign 0 is plus and 1 minus. [Rounded](rounded.csv) gives both crossing positions for area exponent 3/2. [Independent quadrature](quadrature.txt) reports the maximum discrepancy. Numerical low digits and plots may vary by platform.
