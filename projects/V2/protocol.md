# V2 • Food prices and the part of the year still to predict

Pretest inspection covered metadata, forecast row labels and counts without forecast values, date listings and digit-masked release layouts. No scoring or fresh price outcomes inspected. This is an archival test with known macroeconomic events, not a prospective trial.

## Inputs and timing

Use USDA ERS Food Price Outlook CPI forecasts from the **previously published estimates** archive. Primary series Food at home, same-year January and September, calendar years 2009–2022 by availability of the BLS monthly archive starting January 2008 and prior ERS methodology ending 2022. Use midpoint of the originally published lower/upper forecast range. Do not assign these ranges confidence levels. Also score All food and Food away from home separately, plus June and November updates. Separately report 2023–2024 using the published midpoint of the current-method historical file (pre-2023 in that file is retrospective and excluded). No pooling these regimes or treating categories as independent. Stop before 2025 because of incomplete collection during the federal shutdown.

Use each reference month's archived BLS CPI release and extract the national unadjusted CPI-U level as printed for that month (Food, Food at home, Food away from home). Use the mean of those monthly levels for annual targets and base, not a newly downloaded revised series. Assume a nominal ERS release on day 25. For each update require previous December released by January 22 and all current-year months before the issue month released by day 22 of that issue month. Exclude incomplete, duplicated or ambiguously matched pairs and report reasons. Require ≥10 eligible primary years or declare the test inconclusive. A separate conservative timing sensitivity uses only prices through two months before each later issue. This is a nominal information set. Check for corrected archive pages and date exceptions where available. Do not claim access to actual internal forecast cutoffs.

## Frozen alternatives and decision

Let C be the previous year's mean level, T=C(1+January midpoint/100), and p_m the previous year's month m index. Freeze each January path for m=1,…,12 at

- **Flat** T.
- **Proportional** p_m T/C.
- **Ramp** p_12 + m(T−p_12)/6.5.

Each path averages T. Replace only observed months by releases. The remaining average of a later published annual forecast F is [12C(1+F/100)−sum(observed)]/r with r months unobserved. Measure absolute remaining-average error in percentage points of C. Its annual contribution is exactly r/12 times this error. Apply the same transformation to range endpoints. A one-step update based on carrying the most recently observed level through the rest of the year is a separate adaptive comparator.

Primary prediction: the Food at home September midpoint beats **even a hindsight oracle** allowed a different convex mixture of all three frozen paths for each year, in equal-year mean absolute remaining error, and still beats it after omitting any single year. Compare strictly using exact rational arithmetic. The oracle error is distance from the realized remaining average to the interval of the three remaining averages. It deliberately uses hindsight to bound what these mechanical updates could explain. A loss or tie defeats the prediction. If January-to-September annual MAE fails to decrease report the premise as failed too. No causal or universal claims about unobserved monthly ERS paths.

## Diagnostics

Report per-year losses, mean errors, paired wins/ties/losses, every single-year omission range, split 2009–2019 and 2020–2022, the three path scores and carry-forward. Show the annual decline partition into decline obtainable by mechanical filling and the residual relative to each path and the oracle. Compare the most and least favorable choices within the later range, and an expanded oracle also allowing the January range (all three paths at both endpoints, convexified). Report remaining widths. These ranges are sensitivity devices, not distributions. Repeat primary arithmetic with nominally one fewer observed month. Check exact annual identities and duplicate release levels when overlap is available. Archive source URLs, hashes and derived inputs, seek independent review before sharing scores. No p-values, model tuning or post-selection of the most favorable category.
