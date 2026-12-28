# Can monthly heat balances distinguish dispatch from performance changes?

## Abstract

We tested whether high monthly fuel heat input conflicts with an upper bound allowing redispatch among coal steam units. After reconciling EPA and EIA records, 85 of 144 West Virginia plant-months qualified. Seventeen exceeded a crude historical gross heat-rate threshold. None exceeded the registered dispatch bound. In a follow-up preserving observed normal-hour energy by unit, 12 of the 17 could be fitted within 2% using historical ranges of monthly heat residuals. At one two-unit plant all 19 qualified months fitted separately with zero error, but a common pair of residuals required 3.290% error. Three months alone prove the lower bound. The conflict concerns a particular load correction. It cannot identify physical deterioration.

## Motivation and design

Fuel per MWh varies with load, ramping, startup, fuel mix and the fraction of power consumed onsite. Prior work examines [load variation in a three-unit coal plant](https://doi.org/10.1063/5.0114161) and [ramp-dependent fuel costs](https://doi.org/10.1109/epec.2009.5420776). [PUDL](https://github.com/catalyst-cooperative/pudl/blob/main/src/pudl/metadata/resources/epacems.py) estimates operational characteristics over three-year windows. Our question is whether a heat total is too large even after allowing unit assignments to change, and whether a fit must change across months. The [search record](sources.md) documents limited priority coverage.

Our [primary protocol](protocol.md) fixed a calibration window of 2019–21 and a later evaluation window of 2022–24. Data are from Catalyst Cooperative's [Public Utility Data Liberation Project](https://catalyst.coop/pudl/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with EPA CEMS and EIA records selected, reformatted and aggregated as described in the [replay guide](README.md). Annual panel eligibility used all years. We fixed calibration coefficients before evaluating later months. These are retrospective checks with a procedural holdout.

## Sample and accounting

Among 41 West Virginia plants in the EIA monthly input table, eight derived at least 95% of heat from coal under steam prime mover ST each year. Requiring at least two CEMS units, a stable active set across years and EIA links left four plants and ten units. Each retained unit had one unique boiler-generator pair in the available crosswalk. No monthly EIA total was allocated across units.

We used fixed UTC−5 and summed CEMS heat in MMBtu. Gross energy is reported average MW times operating hours summed in MWh. EIA-923 records fuel and **net** output. We summed EIA plant rows over fuels. Total and electricity-only EIA heat agreed in the held-out panel. A month required positive output, at least 200 summed operating hours, net/gross in [0.80,1.02] and EIA/CEMS heat in [0.95,1.05]. The [full screen](bounds.csv) qualified 85 months, with 42 failing solely on fuel reconciliation and 17 failing other or combined conditions. No retained positive-time records had missing load or invalid values. Gaps count as absent activity.

Net/gross among qualified months ranged from 0.824 to 0.938. Annual aggregation did not eliminate ledger differences. Across all 12 plant-years, including excluded months, the absolute annual heat difference was 1.29–10.21% of CEMS heat. Between 42.9% and 100% of the sum of absolute monthly differences remained after annual netting. Potential causes include reporting conventions, meter corrections and differences in coverage. These checks cannot assign a cause.

## Primary upper bound

A normal hour has full operation, positive load and heat, and two immediately preceding full hours. Each unit's slope b is the least-squares slope of hourly heat on MW with intercept, clipped to [5,12] MMBtu/MWh. Set a to the nonnegative part of the nearest-rank 99th percentile of heat minus b times load, and C to 105% of peak calibration load. These coefficients use 175,007 normal hours for regression and all valid calibration activity for peak load. An [independent fit](audit_train.txt) agreed.

For unit i let Uᵢ be operating hours and Xᵢ exceptional active records outside normal hours. Given plant gross energy G and heat Q, compute

    M = Σ[aᵢ Uᵢ + 0.5(aᵢ+bᵢ Cᵢ)Xᵢ] + max Σ bᵢ Eᵢ
    0 ≤ Eᵢ ≤ Cᵢ Uᵢ,    Σ Eᵢ = min(1.01 G, Σ Cᵢ Uᵢ).

Reject nominal G beyond combined capacity as outside support. Allocate in descending b order, since any energy moved from lower to available higher slope weakly increases the objective. The bound relaxes chronology, ramping, minimum loads and unit energy assignments. The additive exceptional allowance is a stress assumption. A percentile of historical hourly observations is neither a physical maximum nor a prediction interval for monthly means.

We predicted 0.98 Q > M in two consecutive qualified months at some plant. **No qualified month crossed.** The largest ratio was 0.9342. Even fixing actual unit energy with individual 1% slack gave a maximum of 0.9447. Removing both measurement slacks while retaining dispatch gave 0.9609. Omitting the startup allowance alone gave 0.9474. All registered variants, including unrestricted calendar availability and summing unweighted hourly load readings, also had zero crossings ([results](results.txt)). The most permissive totals-only version allows every unit's full calendar hours plus an exceptional allowance every hour. Its maximum was 0.5831. Such a loose model is weak evidence about actual operation.

A crude alarm compares monthly gross heat per MWh to 105% of its plant's pooled calibration value. Seventeen alarms resulted. Applying the same rule to EIA heat over net generation using its own positive-month baseline identified nine alarms. Only five coincided. Choosing the reporting system changes the label even after the reconciliation screen.

![Monthly heat rates and fit constraints](residuals.png)

*Figure 1.* Left, gross alarms and percentage departures of adjusted heat from the optimized upper bound. Right, minimum worst relative errors when residuals can change monthly or must be shared, with a 2% line. Both panels use the same 85 months but different models.

## Follow-up with unchanged dispatch

After the primary null we [specified](residual-plan.md) a sensitivity on the same observations. Keep exceptional observations fixed and use only normal hours for relative error. These account for at least 97.6% of heat and 98.6% of energy in every qualified month. Let Hₘ denote plant normal heat, Nₘᵢ the normal hours on each unit and Eₘᵢ its actual normal gross MWh. Set

    Rₘ = Hₘ − Σ bᵢ Eₘᵢ,    errorₘ = |Σ Nₘᵢ rᵢ − Rₘ| / Hₘ.

Constrain rᵢ to the 5th–95th percentile range of calibration monthly mean heat residuals on that unit, with at least 50 normal hours per calibration month. For each month independently, projecting Rₘ onto the interval of possible sums gives the smallest error. The [witnesses](witnesses.csv) interpolate every coefficient from lower to upper endpoint by the same fraction. For a shared vector we minimize the largest error via a linear program. This compares stability of monthly average residuals conditional on fixed calibration slopes and observed normal-hour output.

| EIA ID | Qualified | Gross alarms | Worst separate minimum | Shared minimum |
|---|---:|---:|---:|---:|
| 3943 | 16 | 5 | 2.661% | 4.691% |
| 3944 | 27 | 9 | 4.636% | 5.039% |
| 3954 | 23 | 1 | 4.412% | 6.891% |
| 6004 | 19 | 2 | 0% | 3.290% |

Six alarms fitted exactly, twelve within 2%, and all seventeen within 5%. The 2% count exceeded the predicted half. Of 68 nonalarms, 65 fitted within 2%. The full calibration range permitted 15 of 17 alarms at 2%. A fixed pooled mean allowed none of the alarms at that tolerance. Plant 6004 met the second follow-up prediction. Every month fitted separately, yet the shared error exceeded 2%. Separate annual shared errors there were 1.136%, 1.603% and 1.640% across 8, 8 and 3 qualified months respectively.

## Three months sufficient for the shared bound

The [independent dual calculation](dual.txt) agreed with the four shared minima. Inspection of active constraints suggested a direct post-result certificate for 6004. The following quantities use the fixed slopes. Residual totals and heat are shown in MMBtu.

| Month | N₁ | N₂ | R | H | Coefficient w |
|---|---:|---:|---:|---:|---:|
| March 2022 | 557 | 657 | 754,240.28 | 6,965,168.0 | −35,502 |
| June 2024 | 404 | 440 | 808,299.08 | 3,831,906.4 | 46,051 |
| July 2024 | 115 | 301 | 401,748.67 | 1,773,081.2 | 10,174 |

Both hour columns have zero weighted sum. Hence every constant residual vector, even one outside the historical box, satisfies

    max errorₘ ≥ |Σ wₘ Rₘ| / Σ |wₘ| Hₘ = 0.0328972301569…

by the triangle inequality. Equality is attained by r₁≈764.03836 and r₂≈849.01926 MMBtu per hour, both interior to the historical ranges. The [rational audit](three_months.py) recomputes slopes and normal observations directly from the hourly extract, verifies cancellation and checks that the attaining pair works for all 19 months. Exact arithmetic here describes the reported decimals. It gives no extra measurement precision.

## Limits and interpretation

These data do not force a diagnosis of degradation. The primary upper model is permissive, and absence of an upper violation does not exhibit an hourly dispatch. The secondary mismatch proves that two constant residuals cannot reproduce the specified totals to 2% with those slopes and recorded normal hours. A nonlinear but stable heat curve, ambient effects, altered reporting conventions or shifts in fuels can generate the same mismatch. Comparing the sparse 2024 subset with 2022 does not establish a trend. Missing activity, panel selection on later-year availability and disagreement between fuel ledgers limit generalization. This was a deterministic archive exercise with exploratory comparisons, without population inference or fault attribution.

The possible contribution is an auditable distinction between separate monthly fits and common unit coefficients. A broader study for *Applied Energy* would need independent out-of-state validation, fuel and weather controls and assessment of measurement changes.
