# L3 · Mean-temperature events without sustained local exceedance

[Draft](draft.md) · [Independent field review](field-review.md) · [Original protocol](protocol.md) · [Fractional-day extension](extension.md) · [Mathematics](proof.md) · [Sources](sources.md) · [Synthetic review](synthetic-review.md) · [Archive audit](psl-audit.md)

## Reproduce the model

Run from this directory under Python 3.12.14 with assertions enabled. Primary calculations on the saved inputs use only the standard library. The independent field checker additionally uses NumPy 2.3.5. All tests are deterministic.

```sh
python3 -B checks.py
python3 -B pulse.py > pulse.txt
python3 -B fractional.py > fraction.txt
python3 -B synthetic_check.py
python3 -B short_check.py
python3 -B pulse_figure.py
```

- `pulse.csv` gives the direct and predicted longest positive-mean duration for every registered integer model.
- `four_day.csv` contains signed intervals for 4,096 possible 3×4 binary masks. After the independent review we exported these rows and ran the reviewer's sample-time method against each of them. The check in `short_check.py` also verifies the later two-branch simplification.
- `handoffs.csv` contains 810 three-cell five-day masks after the registered eligibility criteria. Bits 1, 2, 4 index the cells west to east. Every decimal daily mask is the sum of the hot bits. Signed delays are in days per cell. Brackets denote included endpoints and parentheses denote excluded endpoints. Each fractional witness is a triple a|b|h. At integer time t the ith bit is hot when a+ih ≤ t < b+ih.
- `pulse.svg` illustrates two registered checks. Its colors show simulated masks.

## Reproduce the field calculations

```sh
python3 -B analyze.py > results.txt
python3 -B fractional.py --field > field_fits.txt
python3 -B field_compare.py
python3 -B guards.py
python3 -B guard_figure.py
```

`raw.csv.gz` stores six adjacent daily SST values c0 through c5 in hundredths of a degree Celsius, west to east. Files are ordered by site then date. The field analysis has three panels per transect, all six cells and their western and eastern halves. The halves each use a new percentile for their sum. No gap joining or record pruning by observed temperature is performed.

- `daily.csv` reports pooled threshold gaps and all local gaps for evaluation dates. Stored numbers are exact integers. For a local gap divide by 62,000 for °C. For sum_gap or pooled_gap divide by 62,000 times panel size for a mean-temperature margin in °C. sum_gap subtracts the separately computed percentile of the sum. pooled_gap subtracts the sum of local percentiles.
- `events.csv` records each maximal ≥5-day candidate. Detector mean requires sum_gap to pass. Detector pooled requires pooled_gap to pass. cut_centi raises all cutoffs by the given hundredths of °C. The two gap fields are event minima before subtracting this additional margin. edge=1 rows are retained for audit and excluded from counts. overlap counts local series with a ≥5-day run overlapping any day. isolated requires zero overlap. supported requires isolation and the pooled cutoff throughout. single and ordered refer to the registered within-event subrun checks among supported episodes. Daily masks use bit 2^i for local cell i. The optional integer pulse triple gives signed lag, duration, and onset at the first cell in the propagation direction. It is only evaluated for six-cell supported masks spanning ≥3 cells.
- `counts.csv` sums each classification, except that longest durations are in days with zero denoting no qualifying events. conservative checks the original days under the opposing ±0.10 °C shifts. Its primary interpretation is the six-cell mean detector at cut_centi=0. Duplicate conservative counts in other panels are ancillary.
- `fits.csv` gives real-delay tests for eligible original six-cell events, using the same interval and witness conventions as `handoffs.csv`. A header alone denotes no eligible cases. The mask order is geographical even for negative h.

The [guard-day analysis](guards.md) is a separately registered exploratory follow-up. guards.csv gives each window, signed threshold shift, mask sequence, minimum coverage flag for the original five days and real pulse fits. guards.svg plots unshifted observations. No core outcome is recoded. The independent field comparison should print 48216 2453.

## Retrieve the full inputs

Data attribution follows [Huang et al. (2020), NOAA 0.25-degree Daily Optimum Interpolation Sea Surface Temperature, Version 2.1](https://doi.org/10.25921/RE9P-PT57), NOAA National Centers for Environmental Information. The four coordinate transects and years are in [protocol.md](protocol.md). Accessed 2026-12-28 via CoastWatch, PSL and NCEI. Use of PSL data for 1992–98 relies on the documented identity of SST for this period, reinforced by the [overlap check](psl_overlap.csv). ERDDAP metadata permit free use and redistribution without warranty and caution against legal use. No bulk global grid is redistributed.

The optional downloads require several GB and can take substantial time. Use Python 3.12 with netCDF4 1.7.6, NumPy 2.3.5 and cftime for the alternate full-grid extract. See [PSL instructions](psl-audit.md).

```sh
python3 -B psl_fetch.py /tmp/l3psl
python3 -B psl_extract.py /tmp/l3psl
cmp /tmp/l3psl/annual.csv psl_files.csv
python3 -B ncei_check.py /tmp/l3ncei
python3 -B fetch.py /tmp/oisst-L3 /tmp/l3ncei /tmp/l3psl
python3 -B psl_overlap.py /tmp/l3psl/historical.csv /tmp/oisst-L3 > /tmp/overlap.csv
cmp /tmp/overlap.csv psl_overlap.csv
```

The CoastWatch and NCEI response hashes and exact URLs are in sources.csv, with separate PSL annual hashes in psl_files.csv. Use empty cache directories for a fresh download, or resume after a timeout with the same paths. Retain the distributed manifests and raw extract so the scripts can check for changes. An upstream archive revision or server outage can prevent a byte-identical repeat. The stored local study inputs suffice for all reported threshold, run and mask calculations.

Expected SHA-256 of the decompressed CSV is `d002e30d1defc3dff5bebd3de49e0040233e3c35ce076d49fdd241d2962ed302`.
