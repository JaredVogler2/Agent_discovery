# B4 · Segment mean removal and Welch peak order

The [methods draft](draft.md) gives the exact phase-averaged sign chart, peak order examples and near-Nyquist bound. Read [primary plan](protocol.md), [extension](supremum-plan.md), [independent numerical assessment](review.md), [independent algebra](bound-review.md) and [search record](sources.md).

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and SymPy 1.14.0. Run in this directory.

```sh
python3 -B models.py
python3 -B test_welch.py
python3 -B supremum.py
python3 -B figure.py
python3 -B lead_check.py > lead_check.txt
python3 -B bound_check.py > bound_check.txt
sha256sum -c SHA256SUMS
```

No network, external data, seeds or stochastic simulation. All records are defined analytically. Last digits in floating comparisons can depend on numerical libraries and hardware. The scripts use numerical tolerances in addition to the supplied file hashes.

* [raw.csv](raw.csv) specifies the full input ensemble by segment length, frequency list in cycles per segment, amplitudes and phase indices multiplied by π/4. Generate a record at times 0 through 9N/2−1. The seven-segment variant takes the first 4N samples.
* [grid.csv](grid.csv) reports the frequency sweep and [spectra.csv](spectra.csv) the primary predicted powers. [comparisons.csv](comparisons.csv) gives margins and counts per design. Differences are bin 1 minus bin 4. Both peaks requires strict local comparisons before and after. Pass order counts the predicted primary ordering in both analyses even for the sensitivity variants. A boxcar is expected to preserve powers rather than pass a reversal.
* [remote.csv](remote.csv) and [global.csv](global.csv) give gain checks at half a bin below Nyquist and across the follow-up grid. [near.csv](near.csv) records offsets 2⁻ᵐ and relative gaps computed with 85 decimal digits.
* Independent scripts [lead_check.py](lead_check.py) (NumPy and mpmath) and [bound_check.py](bound_check.py) (SymPy) give [numerical](lead_check.txt) and [symbolic](bound_check.txt) transcripts.
