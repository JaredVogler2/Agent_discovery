# Source extraction and observation counts

Post-result lead check. With CPython 3.12.14 and pandas 2.2.3 run `python3 -B panel_check.py CACHE` using the four original daily AirData ZIP files in CACHE. The [transcript](panel_check.txt) records counts and recalculated ratios. The script requires the SHA-256 fingerprints of the study downloads. The other [review](review.md) only needs the archived block files.

A separate pivot-table implementation identified the same selected monitor series, dates and concentrations for all 15,868 blocks. Every selected daily record had a matching hourly summary by site, POC and date. The registered percent threshold on the 24-hour block summary does not itself ensure 18 hours of observations. Two dates had hourly summaries with fewer than 18 observations, one at site 41-035-0004 in 2021 and one at 18-095-0011 in 2023.

In an exploratory sensitivity analysis the lead additionally required a matched hourly summary with at least 18 observations, using the minimum count for multiple matches. Repeating complete-block and monitor selection removed one block each in 2021 and 2023. All site-year counts were unchanged. The development ratio moved from 0.99393 to 0.99561 and the 2024 result was unchanged. The primary replication decision therefore persists. Hour counts alone do not validate concentrations or exclude systematic errors.
