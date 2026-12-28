# Soil timing check on 2025 observations

The [plan](plan.md) was frozen in e21f227 after the 2023–24 analysis. Of eight original sites, four supplied at least four eligible wet weeks each in 2025, exactly meeting the coverage requirement. The test used 30 wet weeks and equally weighted station means. The clock offsets were deliberately imposed. No real clock fault was diagnosed.

**The predicted advantage of daily phase minus attenuation failed.** It produced less error at three sites, yet much more at Batesville, Arkansas (1.251 versus 0.513 h). Daily corrected minus joint error was +0.085 h overall. Dropping Arkansas changed it to −0.132 h, while each other single omission gave +0.130 to +0.178 h. This small panel does not establish which method performs best generally.

|Method|Mean absolute error, h|Correct class|Zero-shift false alarms|Paired error, h|
|---|---:|---:|---:|---:|
|Joint|0.497|70.1%|44.8%|0.141|
|Phase only|0.606|64.6%|52.8%|0.081|
|Daily phase|0.524|66.7%|50.0%|0.050|
|Daily phase minus attenuation|0.582|66.3%|52.0%|0.064|
|Two phases differenced|1.533|43.0%|83.7%|0.506|

All three secondary directions held. Joint error was lower than phase only, accuracy was below 80% and its unshifted false alarm rate exceeded 30%. Subtracting each week's unaltered estimate before evaluating the imposed shift reversed the joint advantage over phase only. Changes in weather and station composition are confounded with year.

## Reproduction

Use the [original dependencies](../requirements.txt). From this directory run `python3 -B validate.py > validation.txt` then `sha256sum -c SHA256SUMS`. It combines archived calibration rows with only 2025 in a temporary directory and adapts the original array size and year loop. It checks exact calibration identity and compares the primary table with the independent implementation. See [station scores](station.csv), [controls](summary.csv) and [omissions](validation.txt). No randomness.

NOAA USCRN access on 2026-12-28 UTC. The [manifest](manifest.csv) gives URLs and full file digests. Optional `python3 -B fetch.py /tmp/k1-2025-cache` regenerates the local 2025 subset and manifest, overwriting them. Use a disposable copy because NOAA may revise files.
