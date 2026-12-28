# Agreement between two reference periods can conceal heatwave duration ranking reversals

Research draft · 2026-12-28 UTC · No authorship assigned

## Abstract

We compared the longest summer spells above local 90th-percentile daily maximum temperature thresholds. Instead of examining only the 1981–2010 and 1991–2020 reference periods, we evaluated all eleven 30-year windows between them. In an eight-station US panel, 109 pair-years had the same strict ordering at both endpoints. Three reversed for intermediate windows, all involving Salt Lake City in 2021. In a second, separately specified eight-station panel, one of 98 endpoint agreements reversed, between Buffalo and Boise in 2024. These reversals persisted for consecutive window starts. None of the four survived changing the rule from strictly above to at or above the threshold. Endpoint checks alone can miss duration ranking changes, but the evidence is concentrated in particular summers and sensitive to ties.

## Background

Percentile thresholds allow a hot day to be defined relative to local conditions. Using observations both to estimate and to test thresholds can introduce artificial shifts at reference boundaries [1]. Quantile estimation and the width of the calendar window can also matter [2,3]. We examine a separate issue. When the same two stations have the same strict ordering of longest spells under two reference periods, must that order persist for all intermediate periods? We compare identical target summers across the windows. All targets occur after every baseline, so no observation contributes to its own threshold.

## Data and methods

NOAA GHCN-Daily [4,5] supplied daily maximum temperatures in tenths of a degree Celsius. Two groups of US stations were chosen by geographic variety and metadata availability. The [first plan](protocol.md) specified Tampa, Washington Reagan, Tulsa, St Louis Lambert, Boston, Salt Lake City, Portland (Oregon) and Chicago O'Hare. The [second plan](replication_protocol.md) specified Kansas City, Atlanta, Buffalo, Bakersfield, Reno, Boise, Indianapolis and Detroit after examining the first panel and before viewing the second panel's temperatures. Each group is a convenience sample. There are no cross-group comparisons.

For each day from June 1 through August 31, we pooled observations on the corresponding date and seven days either side over 30 years, including late May and early September as needed. We used calendar dates rather than ordinal days of the year to avoid leap-day offsets. Reference windows started in each year 1981 through 1991. The daily threshold was the sorted temperature at one-based rank ceil(0.9n) for n valid values. We required at least 95% of 450 possible observations at every calendar day and window. Missing, duplicate, quality-flagged or unsourced entries and measurement flags other than blank or H were excluded. All stations qualified. One Tampa reference observation was unavailable on August 1, 2019. A missing Salt Lake City value on August 31, 2025 excluded that target summer. The 79 remaining complete station-summers covered 2021–2025. A separate distribution of NOAA records matched all 75,200 screened dates across both panels after one retrieval retry.

For each station-summer and window we counted the longest consecutive run of daily maxima strictly exceeding their local threshold. A run shorter than three days scored zero. No run extended outside June–August. We computed signed differences for every station pair in each panel using the same start year at both sites. A hidden reversal requires a strictly positive difference at both endpoints and a strictly negative intermediate difference, or the sign-reversed configuration. A persistent reversal requires at least two consecutive opposite interior signs. Ties are never strict reversals. We predicted at least one of each in each panel, requiring at least 100 usable comparisons and 25 strict endpoint agreements per panel.

The predeclared checks also examined the total number of exceedance days, type-7 empirical quantiles (linear interpolation at one-based position 1+0.9(n−1)), inclusive exceedance, and pooling within two days each side. A level-only diagnostic shifted the entire 1981–2010 threshold curve by the mean calendar-day change for each station and window, retaining the new seasonal mean exactly. This removes changes in threshold shape without pretending that individual dates vary independently. All computations used exact comparisons. A second run calculation used distances between nonexceedances.

## Results

|Panel|Pairs by summer|Endpoint tie|Opposite signs|Same strict sign|Hidden|Persistent|
|---|---:|---:|---:|---:|---:|---:|
|First|133|21|3|109|3|3|
|Second|140|36|6|98|1|1|

Both predictions held in each panel. The strongest contrary evidence is that the great majority of endpoint agreements had no reversal, and all three first-panel cases shared a station-summer. The largest margin opposite the endpoint order was two days in the first panel and one in the second.

![Signed differences across all eleven reference periods](reversals.svg)

Figure 1. All hidden reversals under the primary method. The 2021 rows belong to the first panel and the 2024 row to the second. Zero indicates a tie. Adjacent reference windows share 29 years.

### What changed in the daily records?

Salt Lake City's longest spell in 2021 ran June 13–19 under both endpoint windows. Its maximum temperature on June 17 was 35.6 °C. The corresponding threshold increased from 35.0 °C to 35.6 °C for reference starts 1984–1989 before returning to 35.0 °C. Strict exceedance excluded that day for those six starts. The longest qualifying spell fell from seven days to four. Tampa and Boston each had five-day spells. Portland had five or six. Salt Lake City still had three to seven more exceedance days than Portland across every window.

In 2024 Buffalo had five consecutive days beginning June 18 under the two endpoint windows. The observations on June 16 and 17 were both 30.0 °C. For the windows starting in 1985, 1986, 1989 and 1990, both thresholds were 29.4 °C, extending the spell to seven days. Boise's seven-day July spell at both endpoints became six days under those four windows. Its July 18 observation of 38.9 °C matched the threshold for those windows and exceeded 38.3 °C under the endpoints. Buffalo therefore changed from two days behind Boise to one day ahead, despite having three to nine fewer exceedance days throughout. Changes in the ordering of total hot-day counts cannot explain these two station-pair examples.

### Sensitivity

|Alternative|First panel hidden|Same cases as primary|Second panel hidden|Same cases as primary|
|---|---:|---:|---:|---:|
|Type 7|3|3|1|1|
|At or above|3|0|0|0|
|Five-day pool|4|3|3|0|
|Mean shift only|12|0|3|0|

All alternatives used the same eligible station-summers. Type 7 retained each primary case. Including exact ties eliminated all four while producing three different first-panel cases. None of the four primary cases remained hidden reversals when we applied only mean shifts. That alternative generated other reversals of its own, so a change in curve shape is not necessary for a reversal in general.

## Interpretation

Testing only the two endpoint windows fails as a universal check for this definition. Testing the full family is inexpensive. Recording the dates where maxima equal thresholds can reveal why a result depends on the comparison operator. The second panel reproduces the phenomenon using a different pair and year. Neither panel estimates a general reversal rate. Covariation among sites, repeated summers and shared reference years make simple independent sampling assumptions unsuitable. These are exact comparisons on finite records, with no probabilistic confidence intervals, bootstrap or significance tests.

The thresholds represent relative heat. They do not identify physiological risk or absolute temperature extremes. Daily reporting precision, observer practices, station changes, time of observation and heterogeneous urban exposure could affect these records. No homogenization or independent sensor validation was attempted. A decisive next test would use higher-precision observations at a newly specified panel to distinguish the impact of digitization from sensitivity to the climate reference window itself. Any claim of priority would also need a wider literature search. Possible venues for a short methods note include *International Journal of Climatology* and *Climate Services*.

## References

1. Zhang, Hegerl, Zwiers and Kenyon. [Avoiding Inhomogeneity in Percentile-Based Indices of Temperature Extremes](https://doi.org/10.1175/JCLI3366.1).
2. Yang and Xu. [A semi-parametric regression approach to climatological quantile estimation for generating percentile-based temperature extremes indices](https://doi.org/10.1002/asl.724).
3. Brunner and Voigt. [Revealing a systematic bias in percentile-based temperature extremes](https://doi.org/10.5194/egusphere-egu24-1722). EGU abstract.
4. Menne et al. [Global Historical Climatology Network – Daily, Version 3](https://doi.org/10.7289/V5D21VHZ). Sixteen US stations, seasonal TMAX subset, 1981–2025. Accessed 2026-12-28 UTC. Full attribution and station files in the [data archive](README.md).
5. Menne et al. [An Overview of the Global Historical Climatology Network-Daily Database](https://doi.org/10.1175/JTECH-D-11-00103.1).

[Reproduction instructions](README.md) · [Independent check](review.md) · [Search scope and gaps](sources.md)
