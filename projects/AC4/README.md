# AC4 • Catch-can placement and low-quarter irrigation uniformity

For a modeled 12 m head and twelve finite circular collectors, staggering radial positions certifies DU≥0.841683 at nominal readings. A four-ray replicated arrangement admits a compatible profile with DU≤0.776913. The radial advantage comes entirely from the set of measured radii. With an unknown first angular harmonic a three-direction group gives an additional conditional advantage over a single ray. All results are analytical or simulated.

[Manuscript](manuscript.md) · [Proof](proof.md) · [Design disclosure](disclosure.md) · [Searches](sources.md) · [Independent review](review.md)

## Reproduce

Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 on Linux. No observations or outside software sources beyond these packages are bundled. All data are generated from the [radial plan](protocol.md) (a6dbb28) and [directional follow-up](angle-plan.md) (720dc96). Work in this folder.

```sh
export OPENBLAS_NUM_THREADS=1 MPLCONFIGDIR=/tmp/ac4mpl XDG_CACHE_HOME=/tmp/ac4cache
python3 -B search.py
python3 -B certify.py
python3 -B independent.py > independent.txt
python3 -B witness_check.py > witness_check.txt
python3 -B angle.py > angle.txt
python3 -B angle_check.py > angle_check.txt
python3 -B figures.py
```

* [search.py](search.py) runs 12 starts per case, 10 of them randomized with NumPy seed 91463. It writes [witnesses.csv](witnesses.csv) as exact fractions on 121 knots in tenths of a metre. Different LP versions may select different tied solutions. Skip search to verify the archived witnesses directly.
* [certify.py](certify.py) applies [geometry.py](geometry.py) and exact fraction checks to produce [bounds.csv](bounds.csv). A blank upper bound denotes an envelope calculation with only a lower guarantee. Primary n=4096, coarse n=512. [angle.py](angle.py) produces [angular bounds](angle.txt), including a post hoc refinement.
* [independent.py](independent.py), [witness_check.py](witness_check.py) and [angle_check.py](angle_check.py) provide separate numerical and analytical comparisons. [figures.py](figures.py) draws both diagrams. Figure rendering and final floating digits in separate checks may vary by platform. The integer primary calculations and rational constraints determine the conclusions.
