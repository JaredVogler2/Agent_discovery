# H8 • False mergers of sampled disks

The [methods note](manuscript.md) derives a large-radius limit for half-coverage square pixels and two circular silhouettes. The registered finite prediction **failed**. Where it predicted universal merging at an oblique angle, the continuous probability at radius 2,048 was bounded between 0.80454 and 0.80713. A [diagnostic follow-up](finite-plan.md) identifies a nearby lattice direction responsible for much of the discrepancy. All inputs are synthetic, as specified in the [primary plan](protocol.md). No measured images or detector data were used.

[Figure](figure.png) · [Review and independent checks](review.md) · [Search record](sources.md)

## Reproduction

CPython 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No randomness or downloads. Run in a copy of this directory to avoid replacing the archived outputs.

```sh
export XDG_CACHE_HOME=$(mktemp -d)
export MPLCONFIGDIR="$XDG_CACHE_HOME/matplotlib"
python3 -B window.py
python3 -B direct.py
python3 -B finite.py
python3 -B summary.py > summary.txt
python3 -B figure.py
python3 -B area_check.py > area_check.txt
python3 -B lens_check.py
```

A fresh-directory replay from the scripts reproduced all recorded CSV, text outputs and PNG byte for byte. Rendering and floating-point tails may vary by platform. The additional quadrature script prints results directly.

* [Direct](direct.csv) counts out of 256 shifts. Inner, actual and point mergers, mixed-mask discrepancies, invalid components or bounds, and number of pixels within 10⁻¹⁰ of half. Compare the [second implementation](area_check.txt).
* [Grid](window.csv) contains scaled angular offset, predicted and frozen probabilities, sample count, integer counts for inner with extra blur, inner with ordinary pixels and outer, and distance of the nearest score to a decision cutoff. Resolution 2 doubles both dimensions.
* [Continuous](finite.csv) gives candidate normal k, raw projection widths, full-chord guarantee and lower and upper integral bounds for the three lenses. Zero normal denotes an empty case. Irrational reference width is blank. The full unblurred probability lies between inner_lo and outer_hi.
* [Comparisons](summary.txt) give worst endpoint errors in fractions of phases and continuous bound widths. Geometric inclusion is analytical. Calculations use ordinary floating point.
