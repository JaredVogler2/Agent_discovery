# AF1 · A third contact-line reading

[Methods note](draft.md) · [Proof](proof.md) · [Independent check](review.md) · [Literature and access gaps](sources.md)

For a unit-circle force estimate with unit arclength derivative bound and reading error 0.02, the best extra normal direction is 32.45° from front or rear. An interval of arclength 0.04 around either side adds no information. In the alternative equilibrium model a third point anywhere on the circle is redundant. The predicted two-way design conflict did not occur on the synthetic panel.

## Reproduce

Run `sh replay.sh` here. Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The independent polygon programs can take a few minutes. No random sampling, network calls or external measurements. Solver, math library and font differences can affect byte checks. [Checksums](SHA256SUMS) cover scripts, inputs and generated outputs.

* Primary registration 04695d4. `python3 -B inputs.py` generates [equal-area parameters](shapes.csv). The phase is in degrees and n2abs is n²|c|. `python3 -B compute.py > results.txt` uses [geometry.py](geometry.py) and [boundary.py](boundary.py) to produce [all radii](radii.csv), [best positions](summary.csv) and [numerical checks](checks.csv).
* In radii.csv, angle 0 means only the front and rear measurements. Other angles specify the third outward normal in degrees. fixed_P and fixed_Y hold the pressure or transverse load perturbation at zero. inf denotes an unidentifiable linear force. In summary.csv, L and E refer to the boundary and equilibrium models. Each angle field selects one optimizer to numerical tolerance. The cost of one model's design in the other uses the most favorable of all near-optimal designs. compromise minimizes the larger relative radius, recorded as ratio. The columns p,v,w specify a maximizing equilibrium field at the listed E_angle. max_slope is its sampled derivative maximum in magnitude. within checks its relation to the derivative bound.
* `python3 -B independent.py` reconstructs nominal [alternative estimates](independent.csv), then `python3 -B compare.py > compare.txt` checks the 418 matched designs and sensitivities.
* Extension registration 610a196. `python3 -B circle.py > circle.txt` evaluates [continuous optima and test directions](circle.csv). `python3 -B inactive.py > inactive.txt` tests the general [interval endpoints](inactive.csv). For each counterclockwise arc starting at normal 0° or 180°, c denotes the baseline optimal height. Distances are measured from that starting point in arclength. Columns ending in theta refer to disk parameters in radians. Columns ending in degrees give physical normal directions. Gain compares the radius before and after adding the point. `python3 -B figure.py > figure.txt` generates the [figure](figure.png).

The wrapper sets a temporary Matplotlib cache and one OpenBLAS thread, then checks the manifest. Technical derivations including the error normalization and field assumptions accompany the [methods note](proof.md).
