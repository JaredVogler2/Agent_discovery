# S1 • Weekly corn progress and shared emergence delays

[Study and proofs](manuscript.md) · [Figure](figure.svg) · [Primary protocol](protocol.md) · [Follow-up](validation-plan.md) · [Review](review.md) · [Sources](sources.md)

Every season pair admitted a common delay law when planting-week dependence was allowed. Requiring independence ruled out three Iowa pairs because 2019 failed alone, and two Illinois pairs despite feasible separate years. An additional 5% multiplicative stress removed every rejection by the necessary test. These are compatibility results conditional on assumed error bands and a common area per season.

## Offline reproduction

Use a copy because programs overwrite outputs. CPython 3.12.14, NumPy 2.3.5, SciPy 1.17.0 with bundled HiGHS. No random inputs. Use ordinary Python with assertions enabled. No numerical libraries needed for verify.py or bounds.py.

```sh
sha256sum -c inputs.sha256
python3 -B analyze.py Iowa
python3 -B analyze.py Illinois
python3 -B cumulative.py Iowa > Iowa-lead.txt
python3 -B cumulative.py Illinois > Illinois-lead.txt
python3 -B bounds.py
python3 -B certify.py
python3 -B verify.py > verified.txt
python3 -B figure.py > figure.svg
```

The primary solver uses 10⁻⁸ primal tolerance and checks maximum violation ≤10⁻⁶ percentage point. Other solver versions may return different valid witnesses. The verifier checks exact margins and the independent weekly envelope with Python integers. The [lead review](review.md) provides simple contradiction certificates. The study uses all six pairs in each panel and four single-season controls, without population significance tests.

## Optional source rebuild

USDA NASS Crop Progress, April–June releases. Requires internet and Poppler pdftotext (tested 25.03.0) for the PDF cross-check. Original documents stay outside the project. In a working copy run the following before the offline commands.

```sh
CACHE=$(mktemp -d)
for STATE in Iowa Illinois; do
  python3 -B extract.py "$CACHE" "$STATE"
  python3 -B parse.py "$CACHE" "$STATE"
done
python3 -B pdf_check.py "$CACHE"
sha256sum -c inputs.sha256
```

Check source hashes against the archive for updates. A clean-directory replay using the saved original downloads reproduced every CSV, text output and the figure byte for byte.

## File key

* [Iowa](Iowa.csv) and [Illinois](Illinois.csv) give Sunday reference dates, planted P and emerged E percentages. Previous refers to the preceding Sunday in the same release. Raw rows preserve the other columns for inspection. State file suffixes **sources** and **audit** give URLs and hashes, counts and cross-week checks. [PDF table checks](pdf.csv) compare the same releases.
* **scores** rows with equal years denote one-season controls. A uses 0.5 percentage point, Bminus and Bplus use 2. One means feasible. Bminus is necessary, Bplus sufficient. Min columns bracket minimum A and Bminus tolerances, computed only on base rows. Revised uses linked values, drift adds multiplicative error, wide and narrow change support. **witness** stores positive baseline numerical masses, indexed by delay bin, planting week (Sunday's zero-based day of year divided by seven, rounded down) and extra week. **lead** lists cumulative checks of A and Bminus.
* [Integer certificates](integer.csv) store A nonnegative assignment counts at zero error, B+ relative weights with fixed P, and for Illinois 2022–23 B cumulative planted counts by bin with adjusted P. Within each season normalize to the full count, using terminal counts for B. [Verified](verified.txt) prints adjusted planting, weights and check totals.
