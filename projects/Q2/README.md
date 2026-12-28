# Q2 • Station geometry and equipment jumps

[Methods note](draft.md) · [Protocol](protocol.md) · [Extension](extension.md) · [Independent review](review.md) · [Station source, terms and prior work](sources.md)

For one arbitrary jump in each explanation, critical slips for Peak versus Spread were about 21.8 versus 40.9 mm under rigid motion and 216.7 versus 42.2 mm under a free affine background. With bounded symmetric gradients the ordering changes near 0.420 mm/km. For a 20 km rectangular rupture the reversal disappears. These are synthetic displacements on public GNSS coordinates with stipulated errors.

## Reproduce offline

Tested with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Run in this folder with assertions enabled. The inputs are deterministic. Different numerical libraries may change last digits or minimizers in ties. In that case compare threshold bounds and the independent estimates directly.

```sh
python3 -B stations.py
python3 -B study.py
python3 -B independent.py > independent.txt
python3 -B crossing.py > crossing.txt
python3 -B finite.py > finite.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

For optional retrieval in a separate copy run `python3 -B stations.py download > input.txt`. This overwrites the local subset and station selection. Compare the global table hash in [input.txt](input.txt). The live NGL table changes and may no longer match the archived facts.

## Evidence

* [stations.csv](stations.csv) contains the filtered public station facts in the largest candidate window with original longitudes. [design.csv](design.csv) gives projected km for the retained first-window sites, plus membership indicators. [Figure](figure.svg) uses these coordinates and the bounded-strain calculations.
* [support.csv](support.csv) tests consistency at tolerances 10⁻¹¹, 10⁻⁹ and 10⁻⁷ and a coordinate perturbation. [fits.csv](fits.csv) saves all 2,965 subset fits. Coefficients are east and north translations, optional rotation, then optional scale or affine symmetric components EE, NN, EN. [thresholds.csv](thresholds.csv) reports bounds over deletions. Delete is total excluded sites, twice k in the symmetric model. LB and UB bound the whitened residual for one mm of slip except rows beginning cap, which use 40 mm and list no critical slip. Omission fields refer to residual bounds, reversed when converting to slip. Separate40 records disjointness at 40 mm. [Independent estimates](independent.txt) list design, rigid threshold and affine threshold for two deletions.
* [gradient.csv](gradient.csv) contains inner and outer estimates of maximum confusable slip at each component cap in mm/km. [crossing.txt](crossing.txt) gives the inverse cap calculations. The outer polygon can have residual above two. The inner fit supplies a feasible witness.
* [finite.csv](finite.csv) gives critical slip bounds in mm by full rupture length in km. [finite.txt](finite.txt) reports the long-source validation.
