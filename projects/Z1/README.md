# Z1 · Relative deformation under repeated views

[Preregistered model](protocol.md) · [Research note and proof](draft.md) · [Search record](sources.md) · [Independent review](review.md)

Two views leave nonlinear ambiguity. With exact known placements, dense correspondence and the specified derivative regularity, adding two incommensurate translations yields sharp worst-case powers for relative displacement and directional strain. No historical scans were used.

## Offline replay

Python 3.12.14, mpmath 1.3.0, NumPy 2.3.5 and Matplotlib 3.10.8 as tested. The rational certificate uses the standard library only. Inputs are deterministic and synthetic. No external data, licenses, random seeds or network access required. Keep assertions enabled.

```sh
python3 -B design.py
python3 -B certify.py
python3 -B sample.py
python3 -B independent.py > independent.txt
MPLCONFIGDIR=/tmp/z1-plot XDG_CACHE_HOME=/tmp/z1-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

Renderer and font differences can change the image hash.

- [Integer pairs](inputs.csv), [coordinate lattice](grid.csv) and [walk checks](paths.csv) record the deterministic inputs. All positions in the lattice file are multiplied by eight. The scripts regenerate the same families internally.
- [Bounds](bounds.csv) gives outward decimal enclosures for ε=10^(−j). Class smooth has a common Lipschitz derivative bound, rough removes it. Both classes use smooth ripple examples. A and M denote the axial derivative contrast and displacement. The optimizing q for the upper M bound is the travel choice. It also uses the optimized column bound from the A row.
- [Examples](examples.csv) contains exact rational amplitudes. [Samples](sample.csv) records maximum latent and raw residuals for each eligible placement, counts including extrema, measured lattice and analytic contrasts. The rational control at j=0 has zero tolerance with a 3/2 shift. The [independent calculation](independent.py) uses different bounds, so numerical endpoints need not match.
