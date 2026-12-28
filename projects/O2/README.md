# O2 • What a sparse oxygen profile says about the longest low layer

[Draft, proofs and figure](draft.md) · [Protocol](protocol.md) · [Exact-set plan](sets-plan.md) · [Search, licenses and data credits](sources.md) · [Independent review](review.md)

At 100 dbar spacing, calibration on the longest low run gave mean width 131 dbar and 99/104 covered later P18 profiles with sampled lows. Calibration on all hidden crossing pairs gave 575 dbar and 104/104. Linear residual intervals were narrower at 98 dbar and covered 93/104. The target cutoff rose at 50 dbar spacing, tripling width. These are results for artificially thinned CTD profiles. A cap on crossings is an assumption, and nominal transfer coverage is unguaranteed.

## Reproduce

From this directory use Python 3.12 standard library with assertions enabled. No credentials required. Archived [2007](raw2007.csv) and [2016](raw2016.csv) inputs avoid remote changes. Optionally regenerate inputs, exclusions and [source hashes](archive.txt) in a separate copy with `python3 -B extract.py > archive.txt` and verify against the manifest. The source collections may change.

```sh
python3 -B bounds.py > check.txt
python3 -B study.py calibrate
python3 -B study.py test
python3 -B sets.py > sets-check.txt
python3 -B figure.py
python3 -B lead_check.py 2016 > lead_check.txt
sha256sum -c SHA256SUMS
```

The endpoint check must pass before applying the formulas. The independent checker accepts 2007 to limit its analysis to the calibration split. No randomization.

## Evidence map

* Archive logs count missing grid pressures, duplicate rows and invalid pressure or oxygen records by cast. Raw oxygen columns are space-separated decimal µmol/kg readings at even pressures from 100 to 1000 dbar. Station coordinates are degrees.
* [Calibration rows](calibration.csv), [fixed ranks' values](cut.csv), [held-out evaluation](evaluation.csv) and [summary](summary.csv). K counts extra crossing pairs. S is the smallest budget with the target inside the envelope. The abs cutoff is the linear estimate's calibrated error radius. Lengths, errors and interval endpoints in per-station files are in 2 dbar cells. Width fields and aggregate bias and MAE use dbar. Flags low and orig mark sampled lows in the current and primary settings. Empty K and S indicate intentional sensor or pressure mismatch.
* Summary suffix 1 denotes a sampled low and 0 denotes none. The plus, minus and shift summaries use original groups. The changed column compares memberships to the primary group even for a changed threshold. The omitted rows each exclude one latitude fifth of the primary group.
* [Exact-set rows](lengths.csv) and [aggregate sizes](sizes.csv). E is the smallest budget allowing the exact length. For each score cutoff, size and hull count discrete lengths in the feasible set and its inclusive interval, summed across stations. Cover and interval count hits, holes counts records with any exclusions, EgtS counts strict score differences. [Exact checks](sets-check.txt) include both uniform and irregular schedules.
