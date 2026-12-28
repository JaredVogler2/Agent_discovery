# W3 • Absorption ambiguity in a swapped impedance tube

[Methods draft](manuscript.md) · [Prior work and access gaps](sources.md) · [Independent audit](review.md)

The worst-case absorption gap at angular error 0.5° for 30°/150° separations is .1304 about a shared midpoint and .2171 with a shared port. Repeating the shorter separation gives .2297. All values are theoretical. Neither measurements nor instrument performance claims are included. The larger design requires a reason to exclude quarter wavelength and reliable knowledge of geometry.

## Evidence and replay

[Primary plan](protocol.md) 955fe5f and [offset plan](offset-plan.md) ee97f83 preceded the corresponding tests. [Design grid](design.csv) is the only input. Use CPython 3.12.14 and [pinned dependencies](requirements.txt) from this directory or copy the Python files and design.csv into an empty folder.

~~~sh
set -e
python3 -B study.py
python3 -B nodes.py > nodes.txt
python3 -B sensitivity.py
python3 -B independent.py > independent.txt
python3 -B offset.py
python3 -B offset_check.py > offset_check.txt
python3 -B figure.py
~~~

* [Primary comparisons](checks.csv) use pair 0 for a repeated single spacing, 1 for the centered complementary pair. Angle outputs are radians, input theta and epsilon degrees. The midpoint radius is half the witness distance. The no-swap control uses a complete absorption gap. [Zero controls](nodes.txt) set theoretical zeros exactly after checking roundoff.
* [Sensitivity](sensitivity.csv) gives separations in mm, gap diameters, separate angular allowances in degrees, and conservative ceilings under gain error and possible midpoint motion. [Offset tests](offset.csv) report midpoint displacement as a signed fraction of the maximum and angles in radians. The direct coordinate check applies only at fraction +1. [Inversions](offset-limits.csv) use fractions 0, 0.5 and 1.
* Random controls use NumPy default_rng with seeds 31093 and 31094, independently checked with unscrambled Sobol points in [primary](independent.txt) and [offset](offset_check.txt) runs. Assertions use radians. Numerical last digits and figure rendering may vary by platform. No externally sourced code or data are required.
