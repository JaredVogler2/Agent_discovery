# Calibration and procedural blinding

The 2023–25 study failed the precipitation gate. The amended 2017–19 calendar used availability at the development station only. The phrase “complete three-year sequence” in the amendment was imprecise. One 2019 hourly observation outside the analysis months was missing. All 13,176 hourly precipitation comparisons inside those months were available and passed the tolerance, including 767 wet hours. This is an internal comparison of products.

The [integer calculation](audit_threshold.py) confirmed the [development thresholds](thresholds.csv) across 68 rain/dry pairs. Its [output](audit_threshold.txt) is in tenths of a degree on the three-reading sum scale. For the difference of means the thresholds are 0.10 °C on the change rule and 1/15 °C for the post-only control. Both require strict exceedance.

## Paired challenge

The [seed commitment](seed-commitment.md) preceded calibration. Commit 116d221 froze the detector and Gadsden thresholds. Commit 2db69af froze the shuffled challenge and 959ba17 recorded predictions before publishing the key and seed. This was procedural blinding within one environment. Only synthetic labels were withheld. The investigator had access to the source observations.

The [integer audit](independent.py) verifies the seed commitment, identical six-tick sums across all 196 matched copies and every row decision by testing each candidate independently against both other channels. In the [output](independent.txt), final fields indicate whether an isolated channel was injected, whether the exact decision was correct, and the count. The change rule localized 97 of 98 isolated rain injections and flagged two of 98 common rain shifts. On dry windows it localized all 98 with zero common calls. Mean-only rules cannot separate paired copies because their input histories coincide. This test supplies no field labels for sensor wetting.

[Regeneration](regenerate.py) checks the seed and challenge digests after disclosure. The [sensitivity results](performance.txt) limit the comparison. At 0.15 °C the change statistic localized 77.2% of isolated rain shifts against 91.5% using post-event readings alone. Success at 0.30 °C gives little basis for selecting a universal detector.
