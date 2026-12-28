# T2 • Averaging order in a seasonal vegetation response

**Contains modified Copernicus Sentinel data 2021.**

[Methods note](manuscript.md) · [Map](figure.png) · [Primary plan](protocol.md) · [Moment diagnostic](moment-plan.md) · [All-cell bound](upper-plan.md) · [Review](review.md) · [Sources and terms](sources.md)

The three primary predictions failed. Averaging order nevertheless changed the seasonal response by at least 0.02 in 69 of 393 California valley cells and 86 of 381 Iowa cells. In all 874 eligible 400 m cells, preserving the first and second moments of paired spectra kept the raw contrast within 0.005 of nominal for weight multipliers in [0,2]. The latter is a numerical, conditional sensitivity bound. These are computational results without measured canopy loss.

## Reproduce offline

In a copy, because scripts overwrite outputs. CPython 3.12.14, NumPy 2.3.5, SciPy 1.17.0 with HiGHS, Matplotlib 3.10.8. No random draws. Use assertions. The LP diagnostic can take a few minutes. Calculation order and libraries can affect trailing digits and the particular optimal certificate.

```sh
sha256sum -c inputs.sha256
export OPENBLAS_NUM_THREADS=1
export XDG_CACHE_HOME=$(mktemp -d)
export MPLCONFIGDIR="$XDG_CACHE_HOME/matplotlib"
for p in valley iowa sierra; do python3 -B analyze.py "$p"; done
for p in valley iowa sierra; do python3 -B source_check.py "$p"; done > source_check.txt
python3 -B lead.py valley > valley-lead.txt
python3 -B lead.py iowa sierra > transfer-lead.txt
python3 -B figure.py
python3 -B moments.py
python3 -B check_moments.py > moment-check.txt
OPENBLAS_NUM_THREADS=1 python3 -B upper.py > upper.txt
```

The [input hash list](inputs.sha256) covers the extracted arrays and numerical response specification. A fresh-directory replay from cached satellite windows, metadata and pinned public source reproduced the inputs, figure and all recorded text and CSV outputs byte for byte.

## Optional source rebuild

Use a fresh copy. The original download requires access to Earth Search and HTTPS range reads of public Sentinel-2 COGs. The cache contains only item metadata, cropped arrays and the [public coefficient source](https://raw.githubusercontent.com/sentinel-hub/custom-scripts/master/sentinel-2/fapar/script.js). The extraction environment used GDAL 3.10.3 Python bindings and NumPy 2.2.4. Matching the input hashes checks the combined extract. Compare the downloaded native-window hashes to the site manifests for upstream changes. The coefficient reader rejects changes to the source file.

```sh
CACHE=$(mktemp -d)
python3 -B coefficients.py "$CACHE"
for p in valley iowa sierra; do /usr/bin/python3 -B extract.py "$CACHE" "$p"; done
sha256sum -c inputs.sha256
```

## File key

* Each NPZ holds **dn** (two dates, 400 rows, 400 columns, nine channels) and solar zenith in degrees. July precedes September. Divide B03 and B04 by 40000 as they are sums of four native samples, coded zero when invalid. Divide B05 B06 B07 B8A B11 B12 by 10000. Last channel is SCL. Row and column are zero-based offsets from top left. Site suffix **sources** gives native crops and hashes.
* [Response](response.json) uses bias first in each row. Normalization bounds cover eight bands, cosines of view and sun zenith, then output. **qa** gives counts by stage. **cells** reports date-level F, C, second-order and diagonal corrections, error bound, affine error, mixing excursion and intermediate responses. Correction and bound columns in clipped cell records describe the underlying raw computation and should not be applied to clipped values. **scores** records counts, errors and sensitivity variants. F_loss means fine-scale loss at least 0.02 and C nonnegative change. C_loss reverses the roles.
* [Moments](moments.csv) records four radii D for raw and clipped outputs, together with condition and feasibility checks. [Witness](witness.csv) stores raw contrast, perturbation and fitted values for the largest raw D4 **in the subset**, in row-major order of valid pixels in the selected cell. [All-cell results](upper.csv) store bounds, usually conservative.
