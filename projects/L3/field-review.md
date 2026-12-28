# Independent field classification • 2026-12-28 UTC

The lead helped recover NOAA data, had seen the synthetic question and primary scaling constant, and froze [a separate implementation](field_check.py) at 6d52075 before computing or receiving field outcomes. The same inputs and protocol were used. This cannot detect a common error in the product or establish transport of water.

The checker uses partitioned order statistics, integer cyclic array shifts and convolution to mark the union of all five-day windows. Its [first results](field_check.txt) agreed with the primary event, isolation and support counts for all 48 combinations. After seeing outcomes the lead added [a comparison](field_compare.py). All 48,216 panel-days agreed on cell and aggregate margins. All 2,453 included event records across overlapping controls agreed on dates, daily masks, overlapping local count, isolation and support. These records include repeated analyses of shared measurements.

The six-cell prediction of isolation passed once in 221 events. Japan, 26–31 October 2018, missed support by 14160/(62000 × 6) ≈ 0.0381 °C at its worst daily pooled margin. No primary case reached the ordering or motion tests. Two five-day periods in **one** eastern three-cell Australian control passed support. Each also appeared under the alternate detector. Their minimum margins above the mean of the cell thresholds were just 1494/186000 and 2974/186000 °C. Neither is robust to the registered threshold increase. They cannot rescue the failed primary support prediction.

From this folder after generating the primary tables, run `python3 -B field_compare.py` with NumPy 2.3.5 and CPython 3.12.14. Expected output is `48216 2453` with exit status zero.
