# V2 · Yearly food inflation forecasts after observed months are removed

[Research note](draft.md) · [Original registration](protocol.md) · [Precision follow-up](precision-plan.md) · [Archive correction](vintage-plan.md) · [Independent review](review.md) · [Sources, rights and limitations](sources.md)

The primary legacy midpoint advantage over a hindsight mixture of frozen paths reversed on omitting 2022. In a separate follow-up, a half-point rounded carry forecast beat the old September midpoint after every single-year omission. The 2023–24 comparison favors the newer midpoint. This study does not estimate the agency's actual monthly paths.

## Offline replay

Tested with Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. Use assertions. Forecast scoring is deterministic and uses rational arithmetic. CSV results are rounded to nine decimals. From this directory run

```sh
python3 -B validate.py > checks.txt
python3 -B evaluate.py > evaluation.txt
python3 -B precision.py > precision.txt
python3 -B vintage.py > vintage.txt
python3 -B independent.py > independent.txt
python3 -B carry_check.py > carry_check.txt
MPLCONFIGDIR=/tmp/v2-plot XDG_CACHE_HOME=/tmp/v2-plot python3 -B figure.py
sha256sum -c SHA256SUMS
```

Renderer or font changes may alter the figure hash. To retrieve again, in a separate copy run `python3 -B fetch.py` followed by `python3 -B vintage.py --download` before replay. Retrieval needs curl and makes 204 BLS release requests plus archive index and ERS CSV requests. Dynamic HTML and updated ERS files can change source hashes. Vintage retrieval checks its previously published ERS file against the just-recorded hash. Compare dates, selected price values and forecast rows to this snapshot even if source hashes change. Do not treat a later snapshot as the registered panel by default.

## Data guide

- [BLS values and release URLs](prices.csv) include prior and current unadjusted levels and flags for correction wording. See [checks](checks.txt) and [sources](sources.md). The 2008 levels provide the base for 2009.
- [Forecast rows](forecasts.csv) follow [source regime IDs](forecast_sources.csv). Regime 0 uses 2009–22 original lower and upper bounds. Regime 1 uses 2023–24 historical bounds and published midpoint. [Earlier records](earlier.csv) restore original early 2023 estimates for [corrected diagnostic results](realtime.csv). Keep the initial results to trace the revision.
- [Yearly scores](losses.csv) and [aggregates](summary.csv) use categories all, home and away. Month m is the issue month. Lag 0 assumes prices through month m−1, lag 1 through m−2. Base, unobserved and implied are index levels. Realized, jan and later are annual percentage changes. jan_mae, later_mae, decline, filling and residual are annual percentage points. Remaining and comparator losses, width and omission gains are percentage points of the prior mean for the unobserved part. Positive residual and win counts favor ERS.
- [Rounding rows](rounding.csv), [aggregates](precision_scores.csv) and [omissions](precision_omissions.csv) use annual percentage points. Here positive gains and wins favor carry. A dropped year of zero means the full panel. Threshold is twice the unrounded carry gain. Negative values indicate that even the unrounded carry comparison failed. The 2023–24 tenth-point scores are separate from all legacy step sizes.
