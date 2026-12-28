# X1 • Repairing one quadrilateral origami loop

[Manuscript](manuscript.md) · [Initial plan](protocol.md) · [Continuous bounds plan](continuous-plan.md) · [Threshold follow-up](threshold-plan.md) · [Second derivation](review.md) · [Numerical verification](arithmetic.md) · [Search log](sources.md)

In the regular chamber of this model, independently adjusting the four vertices strictly underestimates the required maximum ray rotation for an incompatible loop. Sharing side directions costs at most twice as much. Both extremes are sharp, with the lower endpoint an infimum. This concerns one ideal hinged patch. No hardware was tested.

## Replay

CPython 3.12.14 on Linux, [pinned versions](requirements.txt), no random draws and no downloaded inputs. Run from this directory. A new directory with the scripts alone reproduced the tables, printed results and figure byte-for-byte. Floating-point outputs and rendering may vary across platforms.

```sh
python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B generate.py
python3 -B analyze.py > results.txt
python3 -B independent.py > independent.txt
python3 -B continuous.py > continuous.txt
python3 -B verify.py > verify.txt
python3 -B integer_check.py > integer_check.txt
python3 -B threshold.py > threshold.txt
python3 -B figure.py
```

* cases.csv records clockwise vertices, modes and degrees. results.csv records initial log absolute product, chamber margin, independent and fixed budgets, explicit shared witness cost when available and numerical diagnostics. margin status means the required safe margin was not established. min_side uses unit incircle radius. max_error combines quaternion and propagated-tangent closure residuals where applicable.
* grid.csv contains extrema of log absolute product at each test tolerance using nine choices per ray. kinematics.py tests finite rotations from the corrected global directions. independent.py is the reviewer's tangent calculation.
* proposals.csv gives sign d for maximizing d times log absolute product, independent budget in degrees and lower and upper angular proposals from 8 and 32 intervals. The mixed 32-interval pairs are checked by verify.py and integer_check.py. In certificates.csv divide score bounds by 10¹⁴ and ratio and normalized width bounds by 10⁹. The later integer check recomputes the endpoint signs with separate rounding and verifies the normalized cost bounds. threshold.txt records the separate test for case 780.
