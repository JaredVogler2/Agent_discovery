# B3 · Nonlinear decay through an unknown monotone detector

[Methods note](draft.md) · [Proofs](proof.md) · [Independent review](review.md) · [Search log](sources.md)

A single unattenuated trace cannot settle the damping law. Equal readings taken before and after a known pre-detector attenuation change that conclusion. For the stated power-law envelope and ordered timing boxes, compatible rates form an interval. Every contradiction can be located in at most **three matches with fixed gain or four with a gain band**. Both sizes are sharp. This is synthetic evidence under a shared detector, common gain and independent timing boxes. A weak nonlinear example can be mimicked by relative gain drift below 0.3%.

## Reproduction

[Primary registration](protocol.md) 0f0cd89 and [smaller obstruction follow-up](small.md) 21f2a24. All inputs generated from those specifications. No external data, third-party images or random seeds. Use a disposable copy with assertions enabled. Tested with Python 3.12.14, mpmath 1.3.0, NumPy 2.3.5 and Matplotlib 3.10.8.

~~~sh
python3 -B grid.py > grid.txt
python3 -B decay.py > drift.txt
python3 -B verify.py
python3 -B check.py > check.txt
python3 -B small.py > small.txt
MPLCONFIGDIR=/tmp/b3mpl python3 -B figure.py
~~~

- [geometry.py](geometry.py) gives elimination and local tests. [grid.txt](grid.txt) counts exact grid decisions by five-bit compatibility pattern in increasing exponential base order, aggregated across gain settings.
- [endpoints.csv](endpoints.csv) gives all 48 normalized rate intervals, with 1 indicating the gain band or linear feasibility in the corresponding flag columns. All endpoints here are included. [drift.txt](drift.txt) gives the greatest fractional gain change required by a linear alternative at the same α.
- An initial numerical check of exact linear data generated spurious noncollinearity from rounding. The analytic delay formula and rational power checks in [decay.py](decay.py) resolve this. [verify.py](verify.py) is a post-run interval check at each decimal bound plus and minus 10⁻¹⁰, using the analytic solution for exact linear matches. It also checks slack at the strict physical boundary. [check.txt](check.txt) is the lead's independent comparison.
- [small.txt](small.txt) columns give family size, perturbation sign, deleted match index starting at 1, and lower and upper rate brackets for λ/log(2) multiplied by 10¹⁴. [small.py](small.py) checks opposite signs and parameter constraints with mpmath interval arithmetic. [Figure](crossings.png) drawn from the registered delay formula and the rate table.

No claims about actual hardware, priority or patentability.
