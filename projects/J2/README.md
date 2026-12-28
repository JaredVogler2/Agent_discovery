# J2 · Can hourly sampling change the ranking of time above local water-level thresholds?

[Primary plan](protocol.md) · [Complete-hour plan](hourly_protocol.md) · [2025 plan](holdout_protocol.md) · [Source log](sources.md) · [Independent review](review.md) · [Full-year bounds](gaps.md)

**The primary and new-year comparisons are inconclusive.** None of nine 2022–24 pair-years met the complete-day inclusion rule. Requiring complete matched hours in a secondary analysis produced 11 strict reversals in 70 comparisons. Only one of three pairs in the new 2025 panel met its complete-hour requirement, below the two needed. These observations establish a caution about the retained hours. They do not establish full-year rankings.

## Methods and evidence

We used verified six-minute NOAA CO-OPS water levels at four sites, ordered from New York Harbor to southern New Jersey. Each comparison is the first gauge minus the next. We used fixed present-day NOS minor thresholds over the corresponding station datum. They agree within 0.36 mm with the equation in [NOAA Technical Report 086](https://tidesandcurrents.noaa.gov/publications/techrpt86_PaP_of_HTFlooding.pdf) after conversion from MLLW. See [metadata](metadata.csv) and the [datum calculation](sources.md). The threshold and reading at each site share the same station-specific reference. Absolute elevations across gauges are not compared.

|Site|Station|Threshold, m above local STND|
|---|---|---:|
|The Battery|8518750|3.105|
|Sandy Hook|8531680|2.923|
|Atlantic City|8534720|3.470|
|Cape May|8536110|2.964|

We required unique six-minute timestamps in UTC, verified status, zero inferred, flat, rate and limit flags and a valid finite height. In 2022–24, 23,576 of 1,052,160 records failed the value, status or flag screen. No duplicate or off-grid timestamp was counted. A single rejected record removes the corresponding day from both stations under the primary design. This amplified the effect of small gaps. Retained days ranged from 212 to 310 and no pair-year reached 95%. All [complete-day results](results.csv) are consequently excluded from the primary claims, including rows displaying reversals.

For a binary threshold series define the reference duration as the number of positive six-minute samples divided by ten. Selecting only minute 0, 6, … or 54 of each hour gives ten estimates in hours. An origin counts as a reversal when the paired difference strictly opposes the reference difference. Ties are distinct. Every sample belongs to one origin, so the mean of the ten estimates equals the reference exactly. A positive run of length 10q+r contributes q observations to each origin and one more to r of them. Thus absolute duration error is at most 0.9 h times the number of runs. Both results apply to retained complete blocks since each has length divisible by ten. The bound uses runs after concatenation. All 32,766 nonempty binary words through length 14 passed both checks and a synthetic pair produced the predicted reversal.

## Exploratory matched-hour comparison

We kept the same filters but excluded a matched UTC hour if any of its ten readings was unusable at either site. This [follow-up](hourly_protocol.md) was specified after the day-coverage failure and inspection of the excluded results. Seven pair-years met 95% coverage. Atlantic City and Cape May in 2022 and 2023 did not. Among all nine, changing the time block at the main thresholds moved one reference difference from a tie to negative, with no strictly opposite reference signs.

|Gauge pair|Year|Matched hours|Six-minute difference, h|Range by hourly origin, h|Reversing minutes|
|---|---:|---:|---:|---:|---|
|Battery / Sandy Hook|2022|8,604|+2.6|−3 to +7|30, 36|
|Battery / Sandy Hook|2023|8,379|−0.4|−4 to +3|18, 30, 42|
|Battery / Sandy Hook|2024|8,587|−2.4|−7 to +5|30, 36|
|Sandy Hook / Atlantic City|2022|8,576|−12.8|−19 to −6|None|
|Sandy Hook / Atlantic City|2023|8,641|−4.1|−10 to +2|48|
|Sandy Hook / Atlantic City|2024|8,566|−1.8|−7 to +3|12, 42, 48|
|Atlantic City / Cape May|2024|8,508|+16.1|+10 to +22|None|

Five of seven pairs by year admitted a reversal. Four of 70 comparisons tied. **No eligible comparison reversed at minute zero**, contrary to the separate prediction, and one tied. The largest discrepancy was 7.4 h. For the illustrated example the retained six-minute totals were 36.3 h and 38.7 h. At minute 36 the respective hourly totals were 41 h and 36 h.

![Largest difference error on the 2022–24 matched hours](origins.svg)

Figure 1. This case was selected for the largest absolute signed-difference error in the exploratory comparison. The full [hourly results](hourly_results.csv) include both sites' totals and every phase.

Using strictly greater rather than greater than or equal produced ten reversals among 70 comparisons. Lowering both local thresholds 50 mm gave eight and raising them 50 mm gave four. Allowing gauges to use different origins yielded 96 reversals and 53 ties in 700 comparisons at the main thresholds. These schedules overlap heavily. The frequencies have no sampling-probability interpretation. [Independent verification](review.md) covers the original and secondary panels conditional on the archived categories.

## New 2025 panel

The new [plan](holdout_protocol.md) was recorded before retrieving 2025 observations. Only The Battery and Sandy Hook passed, with 8,609 of 8,760 hours. Sandy Hook and Atlantic City retained 8,208, and Atlantic City and Cape May retained 8,245. The minimum of two eligible pairs failed. No complete-day pair reached 95% either.

On the sole qualifying pair the reference counts were 11.3 and 11.2 hours. Minute zero gave 10 and 11 hours, changing the order. Six of ten shared origins reversed the reference, with no ties and maximum difference error 2.9 h. There were six reversals with strict exceedance and two at each shifted threshold. Independent origins gave 32 reversals and 31 ties in 100 schedules. The reference separation is just one six-minute sample. This descriptive example cannot resolve the validation requirement. See [2025 results](holdout_hourly_results.csv).

## What remains unresolved

The six-minute count is itself a discretization. Hourly thinning is a controlled operation on these same observations, distinct from NOAA's hourly_height product. A gauge exceedance is not a verified flood impact. Exclusions could coincide with extreme events. A [separate bounds analysis](gaps.md) finds that both full-calendar reference signs remain possible in every 2022–24 pair-year under unrestricted binary completions. This prevents extending the observed rankings to full years without more assumptions. The simple sampling identities are standard arithmetic, and a search of related coastal work did not establish novelty. No manuscript or invention claim is recommended on this evidence alone. A stronger study would independently verify unavailable samples against a second measurement stream, or select sites by coverage alone on a new panel before retrieving heights and registering a comparison.

## Reproduction and reuse

From the repository root with CPython 3.12.14 and the standard library, run

```sh
cd projects/J2
python3 -B study.py && python3 -B figure.py && sha256sum -c checksums.sha256
```

Use the [bounds instructions](gaps.md) for the separate completion analysis. No random numbers, third-party libraries or network access are needed for these reruns.

Source is NOAA National Ocean Service, Center for Operational Oceanographic Products and Services, [Data API](https://api.tidesandcurrents.noaa.gov/api/prod/) and [Metadata API](https://api.tidesandcurrents.noaa.gov/mdapi/prod/), retrieved 2026-12-28 UTC. The [2022–24](snapshot/requests.csv) and [2025](holdout/requests.csv) logs contain monthly request URLs, timestamps, response SHA-256 and parser tallies. The [CO-OPS terms](https://tidesandcurrents.noaa.gov/disclaimers.html) apply. These are unofficial derived classifications. No warranty or separate license for code is asserted here.

Each [original](snapshot/categories.csv) or [2025](holdout/categories.csv) daily grid contains 240 characters in UTC order, with ? for unusable entries. Subtract the local threshold from the level in mm. Code 0 denotes below −50, 1 denotes −50 to below 0, 2 denotes exactly 0, 3 denotes above 0 to below 50 and 4 denotes at least 50. The [day](coverage.csv), [hour](hourly_coverage.csv), [2025 day](holdout_coverage.csv) and [2025 hour](holdout_hourly_coverage.csv) logs list all excluded periods. CSV phase vectors run in six-minute order starting at zero, and signed reference differences and error maxima are in tenths of an hour.

For optional live re-retrieval from this directory use new output paths. The API may revise historical products, and updated metadata could fail the frozen datum check.

```sh
python3 -B metadata.py current_metadata.csv
python3 -B retrieve.py current_panel
python3 -B retrieve.py current_holdout 2025
diff snapshot/categories.csv current_panel/categories.csv
diff holdout/categories.csv current_holdout/categories.csv
```

Retrieval stores one classified cache file per station-month. Repeating the command with the same destination resumes missing months. Raw NOAA responses are never stored by the program.

The lead separately verified coverage, reference differences, hourly differences and reversal origins on all 24 holdout design rows using [check_holdout.py](check_holdout.py). Run `python3 check_holdout.py` in this directory. See [full-year limits](gaps.md) for an exploratory check allowing missing indicators to vary freely and [additional literature](lead-search.md) for an earlier comparison of sampling rates.
