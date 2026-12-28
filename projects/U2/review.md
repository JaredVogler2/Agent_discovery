# Count-only optimum and development audit

For nonnegative date weights p, extend by zeros before and after each chain. The calendar term has coefficients p_s−p_{s−7} on weekly windows. They sum to zero. The sharp upward bias for range one is the sum of positive coefficients, or half the absolute variation, attained by setting the calendar to one at positive coefficients and zero elsewhere. A uniform chain therefore contributes its mass divided by its length.

Write a_j=1/L_j and k=2 log 40. Find λ solving Σ(λ−a_j)₊²/b_j=k. For every simplex vector w,

    λ−a·w ≤ Σ (λ−a_j)₊ w_j ≤ √(k Σ b_j w_j²).

Equality holds for w proportional to (λ−a_j)₊/b_j. The [independent script](independent.py) enumerates possible active prefixes and solves the quadratic with decimal arithmetic. This optimizes the stated bound only among weights constant within each chain.

Before receiving the development interpretation, the lead obtained the [aggregate results](independent-dev.txt) for 22,716 pairs. The score difference 0.02969 exceeds 0.02579 by 0.00391. Doubling the variance proxy removes the positive lower limit. The utility diagnostic also shows a first-week excess. The calculation cannot distinguish recording changes from behavior, cohort composition or data processing. Exact seven-day gaps collapse abruptly in 2004, so the early result cannot be generalized by treating the calendar as unchanged.

## Transfer and the coverage failure

None of the 2006–11 chains passed the registered minimum, so there is no primary holdout estimate. The 1,142 date-matched units have an all-unit calendar allowance of 0.6751. Their raw difference cannot isolate a second-week effect. Even using just the published week-one missing count, no more than 202 of 1,142 pairs can have entries in both weeks.

In the [earlier sample](independent-early.txt) the same calculation used 20,137 pairs. Its 0.03173 difference exceeded the combined allowance by 0.00475. Both early and development windows clear the three-window adjusted threshold at the original variance assumption. Both lose the result if the variance proxy doubles. The early comparison was added after the development coverage break was known. It cannot rescue the original two-era prediction.

## Interpreting the published dates

The [spacing diagnostic](hold-spacing.csv) failed its prediction of fewer than 10% with entries in both weeks for exact seven-day pairs in 2006–11. Combining that failure with the upper bound from the original missing-week margin places the proportion between 10% and 17.7%. In contrast, 36,037 of 39,326 pairs at other spacings had entries in both weeks (91.6%). This wide gap survives without reporting the small-cell breakdown. Conditioning on exact spacing can therefore select a very different subset of the public records. The comparison does not establish the reason for the field change or imply that a week without recorded purchases was unobserved.
