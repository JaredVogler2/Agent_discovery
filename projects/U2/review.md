# Count-only optimum and development audit

For nonnegative date weights p, extend by zeros before and after each chain. The calendar term has coefficients p_s−p_{s−7} on weekly windows. They sum to zero. The sharp upward bias for range one is the sum of positive coefficients, or half the absolute variation, attained by setting the calendar to one at positive coefficients and zero elsewhere. A uniform chain therefore contributes its mass divided by its length.

Write a_j=1/L_j and k=2 log 40. Find λ solving Σ(λ−a_j)₊²/b_j=k. For every simplex vector w,

    λ−a·w ≤ Σ (λ−a_j)₊ w_j ≤ √(k Σ b_j w_j²).

Equality holds for w proportional to (λ−a_j)₊/b_j. The [independent script](independent.py) enumerates possible active prefixes and solves the quadratic with decimal arithmetic. This optimizes the stated bound only among weights constant within each chain.

Before receiving the development interpretation, the lead obtained the [aggregate results](independent-dev.txt) for 22,716 pairs. The score difference 0.02969 exceeds 0.02579 by 0.00391. Doubling the variance proxy removes the positive lower limit. The utility diagnostic also shows a first-week excess. The calculation cannot distinguish recording changes from behavior, cohort composition or data processing. Exact seven-day gaps collapse abruptly in 2004, so the early result cannot be generalized by treating the calendar as unchanged.
