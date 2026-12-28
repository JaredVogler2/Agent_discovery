# W1 • Recovering a rolling-shutter alias order

[Methods paper](draft.md) · [Proof](proof.md) · [Alternative schedules](schedules.md) · [Independent checks](review.md) · [Technical disclosure](disclosure.md) · [Source log](sources.md)

In the two-harmonic model, two exposures of one row period and four fifths of a period identify nine signed alias orders with a suitable frame gap. A 1/9 alternative can omit the interframe clock in exact arithmetic. This is a simulated design. It requires controlled fractional-line exposure, stable timing, a spatially uniform stationary waveform and an observable second harmonic. The identified order still leaves frequency uncertainty when row spacing is uncertain. There was no hardware test.

## Sequence of tests

1. [Primary registration](protocol.md). Exact observables, raw collisions and quantized 256-row grid. [Checks](checks.txt), [results](experiment.txt), [all subsets](summary.csv), [independent 16-bit check](independent.txt).
2. [Continuous registration](offgrid.md). Fresh 512-row cases from guarded frequency bands. [Results](continuous.txt), [subsets](continuous_summary.csv), [independent rounding control](rounding.txt).
3. [Schedule registration](schedule-plan.md). Fresh phases with original grid parameters, including shorter exposures under two gain models. [Counts](schedules.txt), [all orders](schedules.csv).

## Offline replay

Run in this directory. Tested with Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8 and one OpenBLAS thread. All design parameters and rows are generated locally. No data download or camera access is needed. Source links and access limitations are in [sources.md](sources.md).

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B generate.py
python3 -B generate_continuous.py
python3 -B checks.py > checks.txt
python3 -B experiment.py > experiment.txt
python3 -B independent.py > independent.txt
python3 -B continuous.py > continuous.txt
python3 -B rounding.py > rounding.txt
python3 -B schedules.py > schedules.txt
MPLCONFIGDIR=/tmp/w1mpl python3 -B plots.py
sha256sum -c SHA256SUMS
```

The [hash manifest](SHA256SUMS) covers all programs and generated artifacts including schedules. Numeric last digits, compressed bytes or figure rendering may differ with other library or font versions. The full replay on this environment reproduced all hashes.

- [inputs.csv](inputs.csv) uses Python random.Random(41231) and x=j/256. [continuous.csv](continuous.csv) uses seed 10024 and explicit x. Clock columns d and T are seconds, phases phi and psi are turns. Physical frequency is |n+x|/d. Integrated rows come from [experiment.py](experiment.py). [schedules.py](schedules.py) replaces the grid phases from seed 971025 and reuses them across schedules.
- [lists.csv.gz](lists.csv.gz) gives the four surviving order sets per grid case, encoded as space-separated integers. Case numbers are zero-based data-row indices, excluding headers. An empty peak denotes an abstention. In summary.csv each method column counts singletons and each corresponding sizes column sums list lengths.
- [hulls.csv.gz](hulls.csv.gz) gives each surviving order with its smallest and largest accepted x endpoint, colon-delimited. It reports hulls for compactness. The stronger inclusion check in [continuous.py](continuous.py) tests the generated x in the actual accepted union before compression. The rounded grid column is an intentionally invalid off-grid comparison. In continuous_summary.csv width sums refer to the hull for the true order and include full-domain abstentions.
- All error bands are in full-scale units or cycles as specified in the [proof](proof.md). Synthetic quantization omits real sensor noise. Floating-point guards do not constitute a directed-rounding proof.
