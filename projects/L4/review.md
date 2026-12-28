# Independent primary comparison

The lead used the extracted hourly records and registered design before receiving the investigator’s results. The [independent script](independent.py) computes vector sums in the complex plane. For either outward normal, the retained vector contributes minus its length divided by √2. A turn exceeding 45 degrees is possible if the hidden observations can more than offset that negative contribution.

For the cap-only calculation, loop over all possible added observations in the known winning sector. Determine how many more reports each rival can receive while still losing the count comparison, including the tie rule. Use a dynamic program over sectors and remaining reports to maximize their contribution. This avoids assuming greedy selection or discrete concavity. A negative projection can approach zero by letting the corresponding suppressed speed approach zero.

[Results](independent.txt) from 3,350 eligible days show 505 changes in the most frequent sector, 64 observed turns beyond 45 degrees and 853 days permitting those turns under the simple cap. Retaining the original winner excludes 30 of those possibilities, 3.52%, below the predicted 5%. No exclusion contradicted an observed turn. This is a deterministic sensitivity analysis on selected days. The coding and speed filters are shared inputs.

## Temporal transfer

The [second implementation](compare24.py) first reproduces 2023, then checks 2024 from the withheld measurements. It uses the same sector-count dynamic program for both mode tags and maximizes the other projections directly on the reported bin. It checks each upper bound against the actual suppressed vector. Among 3,319 eligible days the mode changed 478 times. Of 820 days with a possible turn, the full mode excluded 41, exactly 5%. The slow-only mode excluded 176, the transverse component 94, axial component 368, geographic octant 493 and magnitude 514. These [totals](compare24.txt) agree with the study. The transfer retains the same sites.
