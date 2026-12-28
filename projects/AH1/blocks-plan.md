# AH1 • Follow-up on ordered extrema certificates

After primary results and comparison with the independent solver, before any block evaluation. The 24 forced primary cases have no fixed universal triple. Can joint necessity and latest levels be decided directly without a solver?

Consider interval constraints on each T_i and finite adjacent lower/upper increments. For the two transformed series x=T+2z for P and x=−T−3z for R, assume each allowed adjacent increment interval straddles zero strictly. P tests x_i≤every next value through 8 steps. R tests x_i<every next value through 4 steps. Assume complete windows at every searched site. Form tight lower/upper envelopes L,U of x. Starting at index a seek the first cut b≥a where

    min U[a:b] ≤ min L[b+1:b+w]

with inclusive endpoints, w the window and strict < for R. If found, continue with the opposite predicate from b+1, giving greedy cuts P,R,P. Endpoint-only sensitivity is outside this proposed theorem.

**Predictions.** Each cut is the latest possible first occurrence in that stage over full ordered scans. Three cuts exist iff the double is forced. Further, the three latest indices are simultaneously attained on one feasible trajectory. Try proof for arbitrary finite alternating sequences of such weak or strict minimum predicates with sign changes and admissible slopes. A possible failure is that the last profile at one cut cannot join the next stage. Check reachability from the preceding endpoint and construct an explicit adversary when a cut fails. No claim about earliest dates.

**Checks.** Compare the cut decision against all feasible cases of the prior full-window settings, including the synthetic positive. Check both latest P endpoints where forced and replay a constructed trajectory for each case (including negative certificates). Compare against a separately encoded joint feasibility solver on at least 500 short random instances, including nonuniform widths, varying strictly positive slope allowances, both strict and weak predicates, varying window lengths and repeated alternation. NumPy seed 68014, length 8–18, first search index 0, horizon truncated to accommodate all windows. Preserve all ties. Include negative controls relaxing alternation or slope assumptions where helpful, separately labeled exploratory. Any proved counterexample or unresolved numerical discrepancy defeats the proposed generalization. The same field data are reused for deterministic validation, with no new empirical prevalence prediction.
