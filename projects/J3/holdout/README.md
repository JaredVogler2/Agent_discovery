# Flight comparisons one year later

[Registered plan](plan.md) at e51963c after inspecting 2024 and before retrieving 2025. All 12 BTS monthly archives were available. Of 7,001,619 rows, carrier and diversion filters left 4,982,495 completed flights and 60,353 cancellations. Four of five previously robust route comparisons met the nine-month rule, exactly the required minimum.

|Comparison|Eligible months or cells|Completed only|360-minute loss|
|---|---:|---:|---:|
|AS–UA, SEA to IAD|12 months|+1.87|−0.09|
|AS–WN, SAN to HNL|Ineligible|—|—|
|AS–WN, SJC to SEA|12 months|−3.21|+3.73|
|DL–UA, SEA to IAD|12 months|+6.19|+4.08|
|UA–WN, TUS to DEN|11 months|+1.38|+2.29|
|B6–NK, matched panel|404 cells|+2.95|+2.53|
|UA–WN, matched panel|1,983 cells|−2.89|−3.04|

Minutes of assigned loss per flight, first carrier minus second, averaged equally over qualifying route-months. Delays are nonnegative and capped at 180 minutes before averaging.

**No eligible target route retained a reversal across the full range of penalties and weights**, as predicted. Two reversed at the reference penalty. The prediction that at least one of the two carrier comparisons would transfer failed. Neither reversed even before dropping months or routes. Across all 27 eligible 2025 carrier comparisons, five reversed at 360 minutes and none survived every individual omission. Changes in common cells and service patterns preclude causal attribution. The penalty is a scenario and cannot establish passenger costs.

## Reproduction

Use Python 3.12 here with assertions enabled. The [direct check](transfer.py) uses exact fractions to independently test penalty and weight endpoints or omission signs for each eligible target in both years. See [signed differences](transfer.csv) and [full results](results.txt). No random seeds.

```sh
python3 -B ../analyze.py > results.txt
python3 -B ../sensitivity.py > omissions.txt
python3 -B transfer.py
sha256sum -c SHA256SUMS
```

Optional upstream regeneration in a disposable copy uses `python3 -B fetch.py /tmp`. This runs the two primary scripts with only the year changed using an external bts-2025 cache. Compare [manifest](manifest.csv) hashes before use. See [data notes](../sources.md) for terms. Retrieval 2026-12-28 UTC.
