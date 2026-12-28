# Independent annual-sum check

The lead worked from the extracted tables and the registration before receiving the investigator's conclusions. The [second calculation](independent.py) starts from the sum for the whole year implied by January. Replace each frozen prefix sum with the published levels. Take the distance between realized annual inflation and the interval of these three mechanical forecasts, allowing the best mixture after observing the outcome. Rescale errors by 12 divided by the remaining months only at the end.

The [output](independent.txt) gives annual mean absolute errors of 2.3672 percentage points in January and 0.6350 in September. The oracle obtains 0.8283. The remaining-month gain is 0.5799 on average but −0.0902 omitting 2022. The stronger registered prediction fails. With one fewer price release available to the mechanical paths, the minimum gain across omissions is 0.3028. That sensitivity changes the comparison information set. It cannot establish when the agency actually froze its inputs.

## Display precision check

The [direct carry calculation](carry_check.py) evaluates the error as the sum of deviations from the last known price across remaining months, scaled by the previous annual sum. In the [output](carry_check.txt), annual absolute error in percentage points averaged 0.1640 carrying August forward and 0.2441 after rounding to a half point, against 0.6350 for published midpoints. With July as the last observation, rounded error averaged 0.2798.

Under an independent rounding origin per year each error can increase by at most half the step. The smallest leave-one-out gain at the earlier cutoff was 0.302977 before rounding, leaving 0.052977 even at a half-point step. This comparison evaluates midpoint error. The published ranges and the agency's decision to revise a forecast are separate issues. The procedure was selected after observing the original comparisons.
