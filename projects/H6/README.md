# H6 · Resampled deposition beside a hidden hiatus

The [methods draft](draft.md) addresses a specified cubic interpolation rule and then all admissible continuously differentiable cubic pieces. These use different bin inclusion rules. See the [primary plan](protocol.md), [independent check](review.md), [class plan](class-plan.md), [correction plan](correction-plan.md), [lead proof review](class-review.md) and [search log](sources.md).

Run here with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. No external data, random seeds or network. All ages and depths are synthetic.

```sh
python3 -B inputs.py
python3 -B check.py
python3 -B independent.py
python3 -B classcheck.py
python3 -B corrected.py
python3 -B tight.py
python3 -B figure.py
sha256sum -c SHA256SUMS
```

* [raw.csv](raw.csv) gives 15 exact anchor geometries and 512 age perturbations, with fraction strings separated by spaces. [results.csv](results.csv) records the theoretical low and high peak scores and attaining bin endpoints, followed by measured scores, phase-grid extrema, instantaneous maximum and derivative error. [errors.csv](errors.csv) counts threshold exceedances across 256 phases per perturbation.
* [classes.csv](classes.csv) keeps the original class prediction and **36 failed LP comparisons**. LP includes the critical bin. grid_LP omits that bin. [posthoc.csv](posthoc.csv) contains the deliberately chosen off-grid 10% example. The original registered separation prediction on its grid failed.
* [corrected.csv](corrected.csv) adds the revised formula, achieved values, minimum depth derivative, optimizer output and count of rational endpoint checks. The prior column flags repeated geometry and width. [tight.csv](tight.csv) reruns the LP after seeing a near-tolerance discrepancy. This additional numerical sensitivity is separate from the registered result.
* Floating-point checksums are specific to this stack. The numerical tolerances are documented in the three plans. The original and corrected class formulas are both implemented so discrepancies remain reproducible.
