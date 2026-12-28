# Calibration checkpoint

Data credit to Catalyst Cooperative, [Public Utility Data Liberation Project](https://catalyst.coop/pudl/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), including EPA CEMS and EIA source records. [Extraction](fetch.py) selects West Virginia rows, fields and years, converts timestamps to fixed local standard time and serializes the subsets as CSV. See [source files](sources.csv) and hourly [byte ranges](ranges.csv). The public data extract contains evaluation years. Only the eligibility rules use later years before scoring. This is a procedural holdout.

The lead used [time-index shifts and a separate least-squares fit](audit_train.py) to verify the registered calibration on the selected panel. All 10 units at four plants passed the count, nearest-rank intercept, slope and capacity comparisons on 175,007 normal hours. This [check](audit_train.txt) shares the input extract and panel selection. It uses pandas 2.2.3 and NumPy 2.3.5. Calibration parameters are fixed in [model.csv](model.csv).

## Testing and cross-month check

For gross target G and available unit energy Dᵢ, any price p bounds the slope contribution by pG + Σ Dᵢ max(0,bᵢ−p). A marginal unit in descending slope order attains the minimum price bound. The [price calculation](independent.py) confirmed [zero crossings](independent.txt).

The [dual audit](dual.py) uses aggregated normal-hour inputs. Subtract the prediction at interval centers, divide by reported heat, and call the resulting vector t. Let X contain hours divided by row heat and w be interval half-widths. For any month weights z with absolute sum at most one, zᵀt−wᵀ|Xᵀz| is a lower bound on the largest relative error. LP duality gives equality after maximizing. [All four optima](dual.txt) agree with the direct fits. The [rational calculation](three_months.py) adds an explicit matching upper bound for 6004. It is a diagnostic selected after seeing the LP, conditional on frozen slopes. Varying slopes or fitting years separately changes the question.
