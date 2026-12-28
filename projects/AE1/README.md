# AE1 · Pacific water-level rankings with missing six-minute readings

**Inconclusive.** Fifteen eligible pair-years in 2024 and none in 2025 fell below the minimum coverage requirement. See the [results and timing diagnostic](report.md) and [independent review](review.md).

[Protocol](protocol.md) · [Derivation](proof.md) · [Source log](sources.md)

## Reproduce from the archived grids

Use Python 3.12.14 with pandas 2.2.3 and NumPy 2.3.5 for the independent check. The principal calculations use only the standard library. No random draws are involved. From this directory run

```sh
python3 -B panel.py
python3 -B audit.py > audit.txt
python3 -B violations.py > violations.txt
python3 -B verify.py > verify.txt
python3 -B analyze.py > results.txt
python3 -B independent.py > independent.txt
python3 -B compare.py > compare.txt
sha256sum -c SHA256SUMS
```

The protocol was registered at e69ba5c. Calibration caps were frozen at e9e1579 before accessing test observations. The [finite checks](verify.py) enumerate short integer records. Clipping to [−1,1] preserves both observed values and the tested classifications at thresholds 0 and 1, making the reference state enumeration exhaustive.

## Grid and output schema

* [2023](calibration.csv.gz) and [2024–25](test.csv.gz) have columns station, utc_day and delta_mm. Each day contains 240 space-separated integers relative to the station-specific threshold, starting at midnight UTC. A question mark denotes an unavailable reading. No joining across year boundaries.
* [Calibration](calibration_caps.csv) and [test coverage](coverage.csv) show valid tick counts, consecutive intact steps, maximum intact jump, minimum compatible integer rate and frozen cap. Rates are millimetres per six minutes. Test violation counts separate neighboring ticks and longer gaps. unknown and unknown_twice count missing labels that could still be either sign at the nominal threshold with cap R and 2R respectively. Blank values denote exclusion.
* [Phase results](results.csv) have one row per eligible year, pair, model and UTC minute within each hour. hour_min and hour_max are signed hourly differences in hours. ref_min and ref_max are signed differences in **tenths** of hours. pos_possible and neg_possible refer to the hourly sign in a possible strict reversal. forced is the mandatory hourly sign (+1 or −1) when all completions reverse the ordering, otherwise zero. loss_increment is present for reversals newly forced with the primary cap and measures the first common increment that removes that guarantee.
* main uses the frozen station caps, double uses twice both caps, free drops the constraints, strict uses a +1 mm cutoff, lower and upper use −50 and +50 mm, and minimum is the descriptive smallest compatible test cap with a floor of 1. Every alternative changes just one setting. [Independent output](independent.csv) combines both possible orientations and uses unsigned necessity.

## Optional live retrieval

[NOAA CO-OPS](https://api.tidesandcurrents.noaa.gov/api/prod/), calendar years 2023 to 2025, accessed 28 December 2026 UTC. Threshold subtraction and quality filtering are research transformations. These products are unofficial. See [attribution, terms and search details](sources.md).

```sh
dir=$(mktemp -d)
python3 -B metadata.py "$dir/metadata.csv"
diff metadata.csv "$dir/metadata.csv"
python3 -B retrieve.py "$dir/calibration" 2023
python3 -B retrieve.py "$dir/test" 2024 2025
for panel in calibration test
do
  diff <(gzip -dc "$panel.csv.gz") <(gzip -dc "$dir/$panel/levels.csv.gz")
done
```

These Bash commands use the original local metadata for the analysis. Reusing the destination resumes cached months. Inspect metadata or response hash differences before attributing changes to methodology, since historical products can be revised and request timestamps necessarily differ.
