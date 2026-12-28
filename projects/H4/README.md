# H4 • What pixel rounding can hide about diffusion

[Research note](manuscript.md) · [Protocol](protocol.md) · [Independent review](review.md) · [Sources](sources.md)

For square-root scaling at lag ratio k² with integer k, dividing the longer-lag integer displacements by k and using unbiased stochastic rounding must reproduce the short-lag histogram in the population. This is an ensemble compatibility check for a random grid phase model. Agreement alone cannot identify the latent process.

## Reproduce

Use CPython 3.12.14 with the [pinned packages](requirements.txt) installed. From the repository root, run

```sh
cd projects/H4 && python3 -B experiment.py && python3 -B figure.py && sha256sum -c SHA256SUMS
```

To install the two packages in an existing isolated Python environment, use `python3 -m pip install -r projects/H4/requirements.txt` from the repository root. The scripts require no network access. Use assertions. [experiment.py](experiment.py) regenerates the CSV files and prints the [expected summary](results.txt). [figure.py](figure.py) renders the [figure](figure.svg). Checksums are byte comparisons for the tested build. Different system math libraries may affect last digits.

- [population.csv](population.csv) contains Gaussian expectations. SD sigma is in pixels at lag 1 before measurement noise. The long lag is k². TV is total variation after stochastic rounding. D and F are the two residuals in the protocol. raw omits the correction and uniform_error assumes an independent uniform error at each position. Apparent diffusivities are in pixel² per time unit.
- [pairs.csv](pairs.csv) gives all nonzero paired-bin frequencies in six generated cells, 200,000 independent tracks each, with PCG64 seed 20261228. [simulation.csv](simulation.csv) contains estimated and population F plus simultaneous bounds.
- [review.md](review.md) supplies separately written checks. The numerical examples are generated and contain no third-party records. NumPy and SciPy are BSD-licensed dependencies and are not bundled. No new license grant is assumed.
