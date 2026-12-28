# What separate temperature channels reveal at rain onset

*Technical note for consideration in Journal of Atmospheric and Oceanic Technology. AI-generated draft pending human review.*

## Abstract

Rainfall and reduced solar radiation can accompany real cooling as well as instrument artifacts. We constructed pairs of synthetic cooling signals that are indistinguishable from the arithmetic mean temperature and identical weather records. We used three reported temperature channels and transferred thresholds from Gadsden, Alabama to Crossville, Tennessee. In a blinded test on 98 rain backgrounds the change rule localized 97 of 98 synthetic 0.30 °C single-channel shifts. It flagged two of 98 matched common shifts. On the same backgrounds a 0.15 °C perturbation localized correctly in only 77.2% of an all-channel sweep. Observed temperature drops were larger at rain onset than in dry low-light controls, but cold and warm channel disagreements were equally frequent. These results establish conditional sensitivity to simulated offsets. They cannot attribute observed cooling to wet sensors.

## Motivation

The [US Climate Reference Network](https://doi.org/10.1175/bams-d-12-00170.1) uses redundant measurements. [Paired-site comparisons](https://doi.org/10.1175/jcli3358.1) and [observer-network comparisons](https://doi.org/10.1175/jtech-d-14-00172.1) address broader differences between records. We ask what information separate channels add when a weather change could mimic an isolated fault. The contribution is a reproducible matched challenge with independent station transfer, not a new voting algorithm. The [prior-work search](sources.md) had incomplete coverage.

## Observations and limitations of the data

The [original 2023–25 plan](protocol.md) failed because every requested five-minute Gadsden precipitation amount was missing. We [registered an amendment](amendment.md) before analyzing the alternative 2017–19 seasons, selected from hourly Gadsden precipitation availability. One 2019 hourly record outside the study months was missing. We used April through September in both stations, retaining the original tests. No geographical substitution was made.

[NOAA GSRN history](https://www.ncei.noaa.gov/pub/data/uscrn/products/gsrn/history/) reports Temp1, Temp2 and Temp3. We matched five-minute UTC times to the [USCRN subhourly product](https://www.ncei.noaa.gov/pub/data/uscrn/products/subhourly01/README.txt), which describes multiple co-located sensors. In the amended months, the three numerical temperatures interpreted as °C lay within 2 °C of the product estimate on 156,079 of 158,112 Gadsden ticks and 157,319 of 158,112 Crossville ticks. Median absolute differences between their mean and the estimate were 0.033 °C and 0.000 °C. Every channel pair differed on more than 1% of validated ticks. These checks support distinct reported channels. Raw electronics, calibration histories and upstream processing were not independently verified.

We required valid event readings in −40 to 55 °C, precipitation in 0–100 mm per five minutes and solar radiation in −30 to 1,500 W/m² with good flag. All 13,176 study hours per station had [hourly totals](https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/README.txt) agreeing with the twelve subhourly amounts within 0.1 mm, including 767 and 1,038 wet hours respectively. This is a timing and units check within a product family.

## Matching and challenge

An onset required ≥0.2 mm ending between 14:00 and 21:55 UTC after 12 dry five-minute intervals. We required 18 complete ticks from 12 before through five after onset and selected the first qualifying onset per day. A matched control used the same UTC minute within 30 days in the same year, no precipitation across those 18 ticks and mean solar ≤300 W/m² during the three ticks starting with onset. We excluded days with eligible rain events and matched without replacement by minimum absolute difference in that mean radiation, then proximity and earlier date. This is a low-light proxy. The median absolute solar mismatch in Crossville was 75.7 W/m², so residual weather differences remain.

For each channel subtract the mean of the three preceding ticks from the mean of the three starting at onset. Call the channel with the lowest change only if its separation from the middle channel exceeds a threshold calibrated as the nearest-rank 95th percentile over the 68 Gadsden pairs (92 eligible rain days). A comparator uses post means alone. Strict thresholds were 0.10 °C for change and 1/15 °C for post means.

For each of 98 pairs (123 eligible Crossville rain days), the lead created two copies of each rain or dry background. One uniformly chosen channel was lowered by 0.30 °C across all three post ticks in one copy. All three channels were lowered by 0.10 °C in the other. Their arithmetic means, weather and prehistories coincide. A rule restricted to those features cannot exceed 50% expected balanced binary accuracy on equiprobable copies. This does not assert that NOAA's operational estimate equals a simple mean.

The [seed commitment](seed-commitment.md) preceded calibration. The lead shuffled cases without dates, pair IDs or keys. The detector processed each row in isolation. Predictions were frozen before releasing the key. This is procedural blinding in a shared environment. [Independent checks](review.md) reproduced thresholds, equal traces and decisions. We resampled the 98 matched background pairs together with their copies 5,000 times, reporting 95% percentile intervals. These descriptive intervals do not reflect serial dependence, future sites or physical fault uncertainty.

## Results

| Background | Rule | Correct single-channel localization | Common shifts flagged |
|---|---|---:|---:|
| Rain | Change | 97/98 | 2/98 |
| Rain | Post only | 96/98 | 5/98 |
| Dry | Change | 98/98 | 0/98 |
| Dry | Post only | 98/98 | 3/98 |

Rain localization was 99.0% (96.9–100%) and common flags 2.0% (0–5.1%), meeting the amended test of ≥80% and ≤10% respectively. The single missed rain injection was an abstention in 2017. The change rule localized 29/30, 41/41 and 27/27 rain injections across successive years. Dry windows had no change-rule misses. Zero observed failures do not establish zero future risk.

![Matched observed changes at left and correct localization under synthetic offsets at right](challenge.png)

In a separate sweep over all three possible channel assignments, rain localization reached 77.2%, 99.0% and 100% at 0.15, 0.30 and 0.60 °C with the change rule. Post means alone gave 91.5%, 99.0% and 100%, but also flagged more common shifts. The sensitivity loss is expected whenever the injection does not exceed the threshold plus the original channel contrast ([proof](theory.md)). A shared shift cancels exactly. The figure uses paired bootstrap intervals on the right. See [full sensitivities](statistics.csv).

In unmodified records the median three-channel mean change was −0.744 °C at rain onset and −0.189 °C on dry controls. The median paired difference was −0.489 °C (−0.689 to −0.256), supporting the registered direction. The cold-channel and mirror warm-channel tests each flagged two rain windows and no dry windows. Equal counts provide no directional excess of cold-channel flags here.

## Interpretation

Separate channels identify large isolated synthetic offsets in this setting. Weather features were held fixed by design and cannot discriminate between a pair's copies. A common cooling response could reflect downdrafts, radiation changes, shared sensor effects or a combination. Differences between channels may reflect response time, quantization, local exposure or calibration. We have no independent wetting labels. Real wetting could affect multiple channels, evolve gradually or depend on humidity. The transferred threshold was assessed on one station. Controlled wetting observations with an independently protected temperature reference would be needed to establish field diagnostic validity.
