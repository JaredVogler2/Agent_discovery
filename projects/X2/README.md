# X2 • Six shadow readings and an unknown clock

[Manuscript](draft.md) · [Proof](proof.md) · [Primary plan](protocol.md) · [Kepler follow-up](eccentric-plan.md) · [Finite follow-up](finite-plan.md) · [Independent review](review.md) · [Prior art](sources.md)

Three pairs at matched sidereal phases recover an ideal clock via line intersections. At finite resolution, 251 of 260 eligible half-hour alternatives can imitate the first dial to ±.005 mm per component at the midpoint. This concerns the existence of two explanations for the same uncertain readings. It does not predict the frequency of confusion in field measurements.

## Offline reproduction

From this directory use Python 3.12.14, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3 and Matplotlib 3.10.8. Inputs are synthetic, no random draws or external data licenses. No network step.

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B generate.py
python3 -B check.py
python3 -B response.py > results.txt
python3 -B independent.py > independent.txt
python3 -B eccentric.py > eccentric.txt
python3 -B finite.py > finite.txt
python3 -B verify.py > verification.txt
XDG_CACHE_HOME=/tmp/x2cache MPLCONFIGDIR=/tmp/x2mpl python3 -B figure.py
sha256sum -c checksums.txt
```

Hash differences on other machines can reflect numerical libraries or fonts. Use verification on archived finite.csv before refitting when checking the specific reported alternatives.

- [geometry.py](geometry.py) uses a uniform spin and analytic circular or Kepler orbit. [inputs.csv](inputs.csv) contains nominal time in seconds and coordinates in mm. Each case lists three pairs at offsets −φ/Ω, 0, +φ/Ω, each repeated M sidereal rotations later. Row index 6 is the independently timed anchor. L, φ and tilt are degrees. True recorded-clock correction is +420 s in rows 0–5. East, north and up use the initial nominal center meridian and latitude 35° N. A positive tilt rotates the north dial axis toward up.
- [geometry.csv](geometry.csv) lists eligibility, minimum elevation and incidence cosine, worst difference and frozen control for the 600 s alternative, followed by absolute clock error in seconds, rotation matrix Frobenius error, tip error norm, reprojection error and absolute determinant of the 2×2 time equations where applicable. Ellipse rows omit the circular solve. [eccentric.csv](eccentric.csv) has selected line 1=center or 2=later, absolute seconds error, minimum signed slope after orienting to the initial derivative sign and scaling by sin Δ/n, and worst Q residual. Calculations use 70 decimal digits with observations serialized to 62 significant digits.
- [response.csv](response.csv) gives fitted local derivative norms and their least-squares lower bounds in mm/s. [results.txt](results.txt) summarizes geometry and sensitivity. [finite.csv](finite.csv) contains the post hoc alternatives with rotation vectors in radians, tip coordinates in mm and the required midpoint radius in mm. See [review](review.md) and the [scalar audit](verification.txt).
