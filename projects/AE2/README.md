# AE2 • Matching complete ribbon histories under periodic coupling

Two rational-width constructions have equal axial responses even when bending variables interact along each ribbon. Their modeled shear contact limits differ. For the specific director model a single ideal strain curve per axis determines exact weighted statistics. The six-by-four equivalence classes are constant across all strictly positive couplings tested by an exact polynomial argument.

[Manuscript](draft.md) · [Derivations](proof.md) · [Independent checks](review.md) · [Design addendum](disclosure.md) · [Prior work](sources.md)

The [construction](protocol.md), [single-coupling inverse plan](inverse-plan.md) and [positive coupling check](positive-plan.md) were registered at 4d65c32, 2af1652 and a881679. Later tests reuse earlier synthetic populations. All designs and analyses are modeled and deterministic. No measured data, external code or random draws.

## Replay

Run in this directory with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No network needed after package installation.

```sh
export OPENBLAS_NUM_THREADS=1 XDG_CACHE_HOME=/tmp/ae2cache MPLCONFIGDIR=/tmp/ae2mpl
python3 -B generate.py
python3 -B cycles.py
python3 -B contact.py
python3 -B directors.py > mechanics.txt
python3 -B independent.py
python3 -B compare.py > compare.txt
python3 -B reduced.py > reduced.txt
python3 -B positive.py > positive.txt
python3 -B figure.py
```

* [Inputs](inputs.csv) record row-major bits (1 means row over), broad flags and reduced width ratios. [Whole signatures](signatures.csv) use digit 2×over + crossed broad flag. Traveling weights are in units a/q. [Size checks](size.csv) include every labelled width layout on the indicated rows and fixed columns 1100.
* [Angles](angles.csv) in degrees include the controlling term and uniform-width control. Below and above are feasibility indicators for the r=2 endpoint checks. [Mechanics](mechanics.csv) tabulates weighted dimensionless energies, their derivatives and alternative derivative weights. [Independent results](independent.csv) at r=2 are checked in [compare.txt](compare.txt).
* [Reduced partitions](partitions.csv) and [positive-coupling checks](positive.csv) report counts by row layout with summaries [here](reduced.txt) and [here](positive.txt). Bit masks with leading zeros are strings. All census comparisons are exact. Last digits of floating outputs and rendered figures can vary on other systems.
