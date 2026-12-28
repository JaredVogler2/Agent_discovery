# Independent route to a station bound

For a retained station let S(t) be customer returns less starts summed up to, but excluding, hour t. A rise S(t)−S(a) across a window forces at least S(t)−S(a)−C removals, since inventory can rise by at most capacity C. Sum positive excesses on any disjoint subintervals. Fix the right endpoint b and let R(a) denote the largest such sum between a and b. Either skip hour a or use a first interval ending at t, giving

    R(a) = max(R(a+1), max over a<t≤b of S(t)+R(t) − S(a) − C).

Maintain the inner maximum by backward scanning. Negating S gives the delivery bound. Both are unconditional on starting stock. The [second implementation](backward.py) uses this argument without simulating the forward station inventory. It also checks hourly net totals against the city file for retained stations.

If P removals are necessary and e are exceptional at stations, ordinary trucks must pick up at least P−e. With d exceptional changes to truck loads they can pick up at most floor((H+FQ+d)/2) since their final minus initial load is at most FQ. Thus e+d must cover P−floor((H+FQ)/2). Apply the same reasoning to deliveries. Only disjoint windows can be added without further accounting for overlap. This bound makes no claim that a feasible set of truck routes exists.

The [backward results](backward.txt) match on 534 stations and 916,714 citywide endpoints. For one truck the handling requirement alone forces 57 exceptions. The joint bound gives 544, dropping to 137 and then zero under the two capacity increases. The primary prediction fails at a budget of 916 under this certificate. Each output block gives fleet, handling-only bound, joint bound and whether that bound exceeds 916.

## Carried inventory

For fixed hourly truck and handling prices in [prices.csv](prices.csv), the [independent check](price_check.py) maximizes each station contribution over paths using only −1, 0 and 1. Each transition pays capacity times the downward change. A zero before and after the month accounts for the free initial and final stocks. Unavailable states receive an infeasible score far below the largest possible sum of absolute net changes. Integer arithmetic gives [the same lower bounds](price_check.txt) as the investigator’s continuous optimization. Equality to the continuous optimum additionally relies on the upper certificate in [the compression proof](compression.md).
