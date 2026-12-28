# H3 independent review • 2026-12-28 UTC

I read only protocol.md and inputs/days.csv before assessing results. Run `python3 -B independent_review.py` from this directory. The program checks date indexing, flags and uniqueness, uses integer arithmetic for nearest-rank and type-7 quantiles and the mean-shift comparison, and compares runs by substring splitting and repeated bit intersections. This is a separate AI review within the same model family. It cannot verify upstream NOAA records beyond the supplied snapshot.

All baseline stations qualify. The smallest pooled sizes were 449 and 149 in the two widths. The missing Salt Lake City value on August 31, 2025 excludes that station-summer. This leaves 133 pair-years. Counting an endpoint tie before assigning equal or opposing signs gives the following results.

|Definition|Same sign|Endpoint ties|Opposite signs|Hidden|Persistent|Overlap with primary|Largest opposite margin, days|
|---|---:|---:|---:|---:|---:|---:|---:|
|Primary|109|21|3|3|3|3|2|
|Type 7|107|21|5|3|3|3|2|
|Inclusive|100|27|6|3|3|0|1|
|Narrow|99|27|7|4|4|3|2|
|Mean shift only|116|17|0|12|11|0|4|

The primary and persistent predictions pass. All three cases involve Salt Lake City in 2021. Tampa and Boston each trail it by two days at both endpoints, yet lead it by one day for starts 1984–1989. Salt Lake City leads Portland by one day at both endpoints, but trails by one or two days over those same six starts. Salt Lake City exceeds Portland by 3–7 **total** hot days throughout the eleven choices. No other primary reversal keeps a strict total-count sign.

The common mechanism deserves emphasis. The seven-day Salt Lake City run starting June 13, 2021 at either endpoint is interrupted on June 17 for all six reversing starts. That day's observed maximum is 35.6 °C. For those six starts the threshold equals 35.6 °C, compared with 35.0 °C for the other five. The longest run contracts to four days. Changing the tie convention loses every primary case even though the count of reversals stays at three. None survives the mean-shift comparison. This pattern is a concrete counterexample to checking endpoints alone, with substantial dependence on the exact heat definition. It supplies no independent replications across the three correlated station pairs. A targeted follow-up would examine reporting precision and thresholds around ties in untouched regions or summers.
