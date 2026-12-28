# A six-minute rate cap failed to transfer across California tide-gauge years

**The registered ranking test is inconclusive.** Of 42 potential pair-years, 15 qualified in 2024 and none in 2025. The [protocol](protocol.md) required at least 18 overall and six per year. No eligible comparison forced a reversal between the hourly and six-minute duration rankings, even at the smallest rate bound compatible with the observed levels. Missing readings could still permit a reversal. Neither result establishes how the excluded stations ranked.

## Measurement and identification

The seven gauges use station-specific NOAA NOS minor flood thresholds in mm relative to STND, fixed retrospectively after checking their consistency with the 1983–2001 tidal datums. We used unique verified, unflagged CO-OPS water levels at six-minute UTC ticks. Of 613,200 possible 2023 readings, 609,419 passed. The 2024–25 calendar contained 1,228,080 ticks, with two absent records and 53,236 rejected by the filters. There were no off-grid or duplicate observations. See [source details](sources.md), [attrition](audit.txt) and [station results](coverage.csv). A threshold crossing is a water-level indicator. It does not establish physical flooding on land.

Each station's [2023 cap](calibration_caps.csv) is 125% of its smallest compatible integer rate, rounded up to a multiple of 10 mm per six-minute step. We froze the cap before retrieving the two test years. A single incompatible observed jump, even across a gap, invalidates the entire station-year. Calibration and test coverage both had to reach 95%. San Francisco in 2024 had only 38,385 of 87,840 valid ticks. In 2025 every station passed coverage, but only La Jolla passed the rate constraint.

| Gauge | Frozen cap | Required 2024 | Required 2025 | 2025 violations, intact | Across gaps |
|---|---:|---:|---:|---:|---:|
| San Diego | 120 | 95 | 202 | 21 | 2 |
| La Jolla | 200 | 105 | 131 | 0 | 0 |
| Los Angeles | 150 | 113 | 190 | 4 | 0 |
| Santa Monica | 310 | 204 | 348 | 3 | 0 |
| Port San Luis | 380 | 206 | 510 | 2 | 1 |
| Monterey | 280 | 225 | 318 | 2 | 0 |
| San Francisco | 170 | 105 | 209 | 4 | 0 |

Required rates are integer mm per six-minute step. At Port San Luis the largest observed intact change was 484 mm, but a drop of 1,020 mm across two steps required a cap of at least 510. Checking intact steps alone can understate the minimum.

## Exact computation and descriptive results

The [projection proof](proof.md) shows that even though consecutive heights constrain one another, individually ambiguous crossing labels at one threshold can be chosen independently. Clip a binary string encoded as T−1 and T to the lower and upper height envelopes. This preserves both the rate limit and every selected label. The sharp [J2 joint interval test](../J2/gaps.md) then handles the overlap between an hourly origin and the full count. In [short examples](verify.txt), direct enumeration matched the projected label sets on all 21,816 cases including 4,644 incompatible records. All 12,800 joint phase calls matched explicit enumeration. A [second implementation](independent.py) calculated the envelopes directly on the test grid. [Agreement](compare.txt) covered all 1,050 model-by-phase decisions.

At six eligible gauges in 2024, the frozen caps left 1,902 of 2,711 missing ticks unresolved at the main thresholds. We compared each pair on the entire year under every admissible completion. The reference duration is one tenth of the six-minute exceedance count in hours. The hourly estimate counts observations at a common minute 00, 06, …, 54. A reversal means strictly opposite signs of the two station differences. The following counts describe possible completions of the same 150 comparisons, without any independence or probability interpretation.

| Model | Reversal possible | Reversal forced |
|---|---:|---:|
| Frozen caps | 100 | 0 |
| Twice both caps | 144 | 0 |
| Missing ticks unrestricted | 150 | 0 |
| Strictly above | 100 | 0 |
| Thresholds 50 mm lower | 117 | 0 |
| Thresholds 50 mm higher | 60 | 0 |
| Minimum compatible caps | 100 | 0 |

The frozen constraints ruled out 50 of 150 unrestricted possibilities but did not force any, including at minute zero. No cap increment to loss of necessity was defined. [All bounds](results.csv) include sign-specific possibility indicators.

## Why did the transfer check fail?

A post-result [timing check](violations.csv) found all 39 incompatible intervals between 30 July 2025 at 07:54 UTC and 1 August at 16:00 UTC. By interval end date, 24 fell on 30 July, 14 on 31 July and one on 1 August. Each of the six affected gauges had a violation on 30 July. The [independent check](independent.txt) located the largest intact jump of 2025 at each of the seven gauges on 30 or 31 July, including La Jolla.

The [USGS magnitude 8.8 Kamchatka earthquake](https://earthquake.usgs.gov/earthquakes/eventpage/us6000qw60) occurred on 29 July at 23:24:52 UTC. [NOAA PMEL](https://nctr.pmel.noaa.gov/kamchatka20250729/) describes West Coast observations of the resulting tsunami. This temporal concentration is consistent with a common disturbance. We did not attribute particular jumps, separate harbor effects or rule out measurement issues. The diagnostic did not alter any date, exclusion or rate.

A one-year maximum with a 25% buffer need not bound exceptional events in a future year. Even successful observed-step checks cannot establish a bound on unseen movements inside gaps. A year's rankings could be disqualified by large motions unrelated to crossing the local threshold. These limitations preclude interpreting the conditional results as a general estimate of coastal ranking errors.
