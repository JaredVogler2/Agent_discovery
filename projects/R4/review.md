# Independent continuous and observational checks

I computed the synthetic bounds from the protocol before seeing the grid results. [tangent.py](tangent.py) uses continuous rates and exact rational enclosures. After each block every cumulative volume between zero and the maximum is feasible by lowering earlier release rates. Let the previous maximum lie in [l,h]. For a proposed next rate q, earlier volume must be nonnegative and bounded by each expression

    s(q) = V₀ + U(t) − τq − (u+r q²)²,

where τ is the within-block time, U is the lower cumulative inflow, and (u,r) runs over (1,k) and, when capacity applies, (0,k+1/C²). Check endpoints and the interior change in slope when required. These expressions are concave. At a trial point with all s nonnegative, q+min(l,min s(q)) is an attainable lower bound. Replace all s by their tangent lines and l by h for an upper bound. Restrict to nonnegative q≤5 where all lines are nonnegative, then maximize the lower envelope of the resulting affine objective lines at endpoints and pairwise crossings. Floating arithmetic only chooses the trial point. Bounds propagate with outward rounding.

Run `python3 -B tangent.py > tangent.txt`. Among 192 cases, 66 gaps meet 0.02 and none remain unresolved. The widest bracket is 3.17 × 10⁻⁸. Three cases overlap the largest bracket. See [output](tangent.txt).

The separate [decimal check](proxy_check.py) was written after disclosure of the empirical counts. Run `python3 -B proxy_check.py > proxy_check.txt`. The [output](proxy_check.txt) gives rounding flag, calibration benchmark, year, complete days, days passing six-hourly checks, hidden dips and dips of at least 0.10 m. The transmitted decimal version yields 3 and 6 hidden days. Rounding the proxy to one micrometer yields 2 and 4. Only zero and two reach the larger shortfall, respectively. The proxy benchmark is descriptive.
