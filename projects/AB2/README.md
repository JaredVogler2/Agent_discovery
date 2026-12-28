# AB2 • Stress ambiguity with uncertain optical dispersion

[Manuscript](manuscript.md) · [Search and provenance](sources.md) · [Independent review](review.md)

The [primary comparison](protocol.md) passed for the synthetic model at .0025 cycles. Both rankings reversed at .010 cycles. In the [continuous-band extension](band-plan.md), all three proposed thresholds are attainable but the predicted numerical interval for 450–650 nm failed. No measured glass data, prescription for loading, or device claim.

## Replay

From this directory use Python 3.12.14. Exact solver and band check use the standard library only. Install [pinned scientific packages](requirements.txt) for independent verification and plotting if needed. With Python available as python3, run the following in a shell. No network or random sampling is needed during replay.

```sh
python3 -B solve.py > summary.txt
python3 -B band.py > band.txt
python3 -B independent.py
python3 -B compare.py > comparison.txt
MPLCONFIGDIR="$(mktemp -d)" python3 -B figure.py
```

- [design.csv](design.csv) contains the complete synthetic inputs from the protocol, including exact decimal strings. Prior literature motivates their scale. No external observations, vendor tables or third-party source code redistributed.
- [cases.csv](cases.csv) records exact D, decimal D in MPa, all-zero-order diameter and feasible branch count. Value is the extra wavelength in nm or reference in MPa, zero for baselines. The exact, scale and slope controls respectively fix both coefficients, fix b=0 and fix a=1. [summary.txt](summary.txt) lists each minimum, number of ties, tied values and signed reference-minus-extra gap.
- [branches.csv](branches.csv) joins by id. Order differences follow the triad order then any extra color. Each interval gives minimum and maximum D, followed by transformed coordinates and original coefficients attaining its upper endpoint at s₂=80 MPa and s₁=80−D. [solve.py](solve.py) checks each witness with exact arithmetic.
- [band.txt](band.txt) lists outward decimal enclosures, bracket tests in thousandths of a cycle and tangent checks. The one False is the failed prediction, preserved. [independent.csv](independent.csv) uses known for exact and rounds to ten places. [comparison.txt](comparison.txt) checks all primary pairs. Figure rendering can vary by font environment.
