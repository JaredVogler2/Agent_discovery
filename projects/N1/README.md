# N1 · Can first-arrival order rule out a single origin?

The [methods note](draft.md) gives an exact source-count result for radial travel, an ambiguity under directional speed and a minimum-radius test. See [first design](protocol.md), [independent review](review.md), [directional design](ellipse-plan.md) and [search log](sources.md). These are synthetic receiver arrays. They provide no warning system or assessment of a real event.

Use Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. From this directory run

```sh
python3 -B simulate.py
python3 -B study.py
python3 -B lead_check.py > lead_check.txt
python3 -B ellipse_input.py
python3 -B ellipse.py
python3 -B lead_ellipse.py > lead_ellipse.txt
python3 -B compare.py
python3 -B figure.py
sha256sum -c SHA256SUMS
```

No external data or network. The first three scripts use the standard library only. Floating results and LP witness selection may differ across software builds. The checksum file records the archived outputs in this environment. Exact verification of supplied witnesses is implemented in [algebra.py](algebra.py) and [ellipse.py](ellipse.py).

* [raw.csv](raw.csv) and [ellipse_raw.csv](ellipse_raw.csv) hold 24 integer seconds per scene and propagation model. Read left to right counterclockwise from angle zero. Angles of separation are in degrees, bearing and axis in radians. The half-width is in seconds. Pseudorandom seeds 7802026 and 7802027 are separate. Within a scene both propagation models share geometry, shift and noise.
* [small.csv](small.csv) counts exhaustive six-receiver cases. [estimates.csv](estimates.csv) records the minimum and the run bound with zero-based sector witnesses. Sector z means angle (z+1/2)π/24. [summary.csv](summary.csv) reports per-stratum multiple detections, overestimates of the true count and gains over the run bound. [lead_counts.csv](lead_counts.csv) gives independent counts.
* [certificates.csv](certificates.csv) lists single-origin rejections by each method, where 1 means reject, 0 means compatible or not excluded and −1 means unresolved. For a harmonic fit the witness gives scaled integer coefficients. For rejection it gives directed receiver pairs whose comparison vectors have a strictly positive dependence. Numeric records the original LP minimum margin or dual residual, respectively. [ellipse_summary.csv](ellipse_summary.csv) records paired gains, losses and counts. [lead_ellipse.txt](lead_ellipse.txt) gives independent post-result checks.
* Both summaries include 95% Wilson intervals for the rejection frequency in each simulated stratum. They describe Monte Carlo precision only. The experiment cannot infer a two-origin delay from rejection.

The program generates all synthetic inputs. It imports no third-party observational data.
