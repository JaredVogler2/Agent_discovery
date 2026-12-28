# U2 • Can an arbitrary common spending calendar explain a diary-week difference?

28 December 2026. Metadata screen before outcomes. Read BLS definitions, documentation and papers plus ZIP directory names and variable headers only for 2001, 2005 and 2011. The daily start variable STRTDAY ends after 2011. The replacement expenditure time fields do not generally give exact start dates. The BLS methods page says diary recording begins the day after the household questionnaire. No assumption of randomized starts. First-week excess is known. The proposed contribution is a bounded-calendar test and a held-out historical comparison.

## Dates, responses and privacy

Use public BLS Consumer Expenditure Diary comma files for 2001–05 development, then 2006–11 holdout after freezing the first analysis. Do not fetch newer outcomes. Use FMLD and EXPD files, no socio-economic variables or dollar amounts. Within an era, identify consumer units by the public NEWID stem excluding the last digit, require unique FMLD weeks 1 and 2 matching WEEKI and that last digit, each with valid STRTYEAR, STRTMNTH, STRTDAY, first start in era and second exactly seven days later. Exclude unmatched, duplicate and invalid pairs with aggregate counts. Match EXPD by full NEWID. Keep observed diary weeks with zero expenditure rows as zeros. Report evidence of source or format anomalies and stop for any consequential departure before refining the design.

Input archives processed in memory, never archive microdata or links between records. Do not output individual records, identifiers, locations, dates or small cells. Publish anonymous pooled chain summaries of at least 50 paired consumer units, source URLs, checksums and extraction code. For each weekday, group occupied first-week start dates into maximal uninterrupted chains spaced seven days apart. Exclude chains with fewer than 50 total pairs from the main weighting analysis. Compare an all-pairs summary including those short chains. Each retained start-date cell contributes the average over paired units beginning then. Each chain contributes the equal-weight average over its occupied dates.

## Estimand and design

Primary weekly response Y is the number of EXPD entries with ALLOC=0, capped at 30 and divided by 30. D=Y₁−Y₂∈[−1,1] compares within a unit. Unit baselines cancel. Model the conditional mean at start s by τ_s+f(s)−f(s+7), where f is any common function of a weekly calendar window with total range ≤1. This permits arbitrary common holidays, trends, month-end and weekly spending shocks on the score scale. The residual τ_s may reflect behavior induced by participation, selection, payday phase specific to cohorts, editing or recording changes. No individual or causal measurement error is identified.

Predict no exact separation of a constant τ from an unrestricted time trend on this design. Derive a sharp calendar bias formula for a weighted average and an explicit optimum among nonnegative weights constant per date within each chain. With chain length L_j and date counts n_s, assign total mass w_j to chain j and let b_j=Σ(1/n_s)/L_j² on that chain. Minimize

    B(w) = Σ w_j/L_j + sqrt(2 log(40) Σ b_j w_j²),   Σ w_j=1.

Use only counts to determine weights. The second term is a one-sided Hoeffding radius at 0.025 under conditionally independent consumer units. Budget two eras by a union bound. Also report the purely deterministic first term and sensitivity to doubling/quadrupling the variance proxy **at fixed weights**. A distribution-free statement about arbitrary calendars is conditional on the common additive effect. No claim that complex survey responses are independent, unbiased or representative of the population.

## Predictions and controls

In **both** eras predict at least 5,000 paired consumer units in retained chains with positive weights and a weighted mean primary D exceeding B. If either criterion fails the forecast fails. Before scoring holdout, preserve the development results with the unchanged estimator and thresholds. The reviewer receives the chain table before interpretation. No adaptive tuning using holdout.

Report the same fixed-weight D and lower bounds for caps 10 and 60, all EXPD rows capped at 30, distinct unallocated UCC values capped at 30 and any unallocated electricity or natural-gas record (UCC 260110 or 260210) as a recurring-expense check. Count entries independent of amount. The utility check is a diagnostic, not a known zero. Compare the unweighted unit mean on all pairs, on retained pairs, uniform per occupied date on retained chains, and the longest chain (break ties by smallest b then earliest start internally). Include calendar bias bounds and conditional radii. Discuss unequal occupancy, entry coding, pair selection, mid-study format changes and common-calendar violations, including the smallest extra weighted cohort-specific bias that would erase a positive lower bound. No unregistered subgroup claims.
