# AC2 · Two-height wake directions under a dead band

[Methods note](draft.md) · [Proof](proof.md) · [Independent review](review.md) · [Prior work and gaps](sources.md)

Synthetic model only. Opposite triggers permit the strongest possible separation of 0° and +1° bias in this model exactly when the positive contrast interval intersects the reflection of the negative one. A schedule's worst-case margin is determined by at most three events. The 0.275° maximum depends on the registered assumptions. Separate thresholds for each direction can erase all separation.

## Reproduce

Run `sh replay.sh` in this folder. Tested with Python 3.12.14, SciPy 1.17.0, NumPy 2.3.5, Matplotlib 3.10.8 and GNU sha256sum. No network access is used. Floating reports, LP witness choices and figure bytes can vary by solver, fonts and platform. The exact numerical margins and verification assertions are the principal comparisons. Replaying overwrites the generated results.

1. `python3 -B inputs.py` builds [inputs.csv](inputs.csv) from [the original design](protocol.md), registered c461282. Signs and observed U−L in degrees are space-delimited and ordered by event.
2. `python3 -B solve.py > results.txt` writes [rational margins](margins.csv) and [paired examples](witness.csv). The program caches repeated event subsets. Reordering and duplication cannot change the feasible set in the reset model. The balanced field checks reflected interval intersection. The seven LP columns follow the table order in the note. lower_only and free_shift record analytic zeros. Each witness gives shared angles, then gain, threshold, interpolation weight, overshoot, true relative direction, previous direction and signed reading error in each world.
3. `python3 -B independent.py > independent.txt` then `python3 -B compare.py > compare.txt` regenerate the [explicit alternative](independent.csv) and compare all numerical columns by ID. Both algorithms use SciPy HiGHS. Only the primary procedure reconstructs rational dual and primal solutions and verifies their equality with exact arithmetic.
4. `python3 -B triples.py > triples.txt` tests [the extension](triple-plan.md), registered 4c15ff2. [Certificate rows](triples.csv) give sign:contrast pairs. Old rows use the first matching input ID for each distinct event set. New rows use sequential IDs 1–120 from Python random.Random seed 20261228, with ten events each. Size is minimum over all subsets examined, restricted to the sign-specific extremes in new rows.
5. `python3 -B figure.py` renders [the figure](figure.png). [Checksums](SHA256SUMS) cover scripts, generated inputs, reports, figure and outputs.

All numerical schedules and paired observations are generated here. The prior-work review includes no imported measurements or datasets. Related literature, preprints, repositories, catalogue queries and the unsuccessful patent searches are recorded in [sources.md](sources.md).
