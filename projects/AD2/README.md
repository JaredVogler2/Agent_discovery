# AD2 • What horizontal light meters can identify

[Manuscript](manuscript.md) · [Prior work](sources.md) · [Review](review.md)

Two synthetic layouts can agree at three workstations while reversing their eye-plane ranking. In the finite-width diffuse model 2m readings identify at most m open bands. Moving a full panel below the sill improves worst-case prediction of smooth optical quantities at a fixed eye position. Illumination and solid angle do not establish personal discomfort.

## Replay

Use Python 3.12.14 and [these package versions](requirements.txt). From this directory run

```sh
python3 -B evaluate.py > summary.txt
python3 -B independent.py
python3 -B compare.py > comparison.txt
python3 -B observer.py > observer.txt
python3 -B warning.py > warning.txt
python3 -B signed.py > signed.txt
XDG_CACHE_HOME="$(mktemp -d)" MPLCONFIGDIR="$(mktemp -d)" python3 -B figure.py
```

The primary and follow-up calculations use mpmath. Independent checks use SciPy and NumPy. No random draws, network calls or collected measurements. All inputs are [synthetic dimensions](design.csv) in m, with additional settings in the three plans. The calculations use a single diffuse aperture, unit luminance unless labeled otherwise. Exact formulas in [optics.py](optics.py) are evaluated at 80 decimal digits. Numerical optimization is checked by residuals and independent calculation. Decimal output does not indicate physically attainable precision.

- [Primary plan](protocol.md). [meters.csv](meters.csv) gives s, a flag for nearest-mm rounding, ascending cuts c1–c3 and difference A−B divided by the full-aperture value at each meter. H1,H2,H4,H3 denote distances s,2s,4s,3s at the sill. Lower meters are .30 m below it. [eyes.csv](eyes.csv) contains normalized vertical illuminance V and solid angle O differences at low (.30) and high (.65) eye elevations. Margin is the smaller of four signed contrasts after choosing the common reversal direction. [summary.txt](summary.txt) reports primary outcomes and exponent checks. [scaling.csv](scaling.csv) gives near-sill mask height h, meter norm delta (Δ), exponents and targets. Initial rows have no ratio. [independent.csv](independent.csv) and [comparison.txt](comparison.txt) hold numerical checks.
- [Observer plan](observer-plan.md). [observer.csv](observer.csv) gives Δ and absolute eye differences D with their local log slope and target. [observer.txt](observer.txt) records final slopes and warnings. [illustration.csv](illustration.csv) uses a diffuse 2500 cd/m² aperture to illustrate a published affine index.
- [Diagnostic plan](warning-plan.md). [warning.txt](warning.txt) retains h, signed eye difference, Δ, signed coefficient and local log slope for the lone warning. [signed.txt](signed.txt) independently checks the zero and limiting coefficient. The initial slope is undefined. Last digits of numerical solvers and image rendering can vary by environment.
