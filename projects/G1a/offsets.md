# One day of schedule offset can suffice

[Follow-up plan](offset-plan.md) committed in a6f36ac after the two endpoint schedules were known. Each month, simulated observers visit on the indicated day and again seven and fourteen days later. The roster and calendar model follow the [primary protocol](protocol.md).

![Schedule grid from June through August](offsets.svg)

Among 2,380 fresh comparisons with different starts, 110 reversed the midpoint shift and 95 reversed it for every allowed source calendar. Among 140 fresh same-start comparisons, one reversed the midpoint and none were robust. No denominator was undefined. All 40 previously evaluated corners matched and were excluded from these counts.

**Both starts were interior in 70 robust cases.** The smallest absolute offset was one day. Starting on day 12 each month in 2005 and day 11 in 2006 yielded a sampled change between −0.353 and −0.030 days, versus a reconstructed full-calendar change of +0.503 to +1.046 days. The signs are stable under the stated date ranges, but the margin is small.

**The other-year prediction failed.** Every robust reversal involved 2005–06. Reusing a single contrast with many masks does not provide independent evidence of prevalence or actual field bias.

Run `python3 -B offsets.py` here with the primary files. Compare the [transcript](offsets.txt) and [exact changes](offsets.csv). Uses standard Python and no random draws. The lead reused the ratio solver, checked midpoints against direct calendar counts and compared the four corners per pair against the original tables.
