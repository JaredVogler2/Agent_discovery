# Independent primary comparison

The lead used the extracted hourly records and registered design before receiving the investigator’s results. The [independent script](independent.py) computes vector sums in the complex plane. For either outward normal, the retained vector contributes minus its length divided by √2. A turn exceeding 45 degrees is possible if the hidden observations can more than offset that negative contribution.

For the cap-only calculation, loop over all possible added observations in the known winning sector. Determine how many more reports each rival can receive while still losing the count comparison, including the tie rule. Use a dynamic program over sectors and remaining reports to maximize their contribution. This avoids assuming greedy selection or discrete concavity. A negative projection can approach zero by letting the corresponding suppressed speed approach zero.

[Results](independent.txt) from 3,350 eligible days show 505 changes in the most frequent sector, 64 observed turns beyond 45 degrees and 853 days permitting those turns under the simple cap. Retaining the original winner excludes 30 of those possibilities, 3.52%, below the predicted 5%. No exclusion contradicted an observed turn. This is a deterministic sensitivity analysis on selected days. The coding and speed filters are shared inputs.
