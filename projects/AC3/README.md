# AC3 • Stroke phasing and external hull work

[Paper](manuscript.md) · [Search log](sources.md) · [Independent review](review.md)

The [primary](protocol.md) prediction failed across all 135 synthetic cells. Velocity variance and drag work selected the same delay. The [analytical extension](extension-plan.md) gives conditions guaranteeing a synchronous upper bound and a mathematical example of distinct minima. All observation-like rows are deterministic computations. No human measurements or external software taken from published studies.

## Replay

Use Python 3.12.14, [pinned packages](requirements.txt) and these commands in this directory.

```sh
python3 -B scan.py > summary.txt
python3 -B independent.py
python3 -B compare.py > comparison.txt
python3 -B extension.py > extension.txt
XDG_CACHE_HOME="$(mktemp -d)" MPLCONFIGDIR="$(mktemp -d)" python3 -B figure.py
```

- [design.csv](design.csv) and [protocol.md](protocol.md) specify the primary inputs and units. [dynamics.py](dynamics.py) implements periodic Gaussian collocation. [grid.csv](grid.csv) stores cell ID, strokes per minute, duty d, travel X (m), skew h, delay q in cycles, V normalized by U², P by KU³, A in m²/s⁴, T in N, minimum and maximum speed at nodes (m/s) and padded pairwise speed ratio relative to synchronous. [cells.csv](cells.csv) gives minimizing delays and normalized power penalties, [refine.csv](refine.csv) the first tied maximum on a denser grid and [summary.txt](summary.txt) the diagnostics.
- [independent.py](independent.py) produces [153 independent pairs](independent.csv) for the prespecified subset. [comparison.txt](comparison.txt) includes errors, speed-ratio flags and a distribution of selected delays. The independent script was corrected after a mismatch as detailed in the paper.
- [extension.py](extension.py) reports the alternate ceiling check then δ, z_V, z_P, shift divided by δ, normalized penalty divided by δ⁴ and maximum absolute difference between resolutions in [extension.txt](extension.txt). No random draws. Floating point last digits and font rendering may vary across platforms.
