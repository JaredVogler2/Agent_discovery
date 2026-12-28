# V3 • Can a high monthly heat rate survive a change in dispatch?

Before tests we inspected archive schemas, source documentation, available years and Parquet group sizes. A footer probe of the wrong columns exposed gross load and SO₂ min/max for three unrelated 1995, 1997 and 2026 groups. No heat inputs, outcomes or data summaries for study years inspected. Use the installed public PUDL stable snapshots at registration (EPA hourly ETag b3f039c0c5e90c82af14004eacc105b8-94). Do not select plants on results.

## Evidence

Take West Virginia steam coal plants as a bounded panel with a single standard-time offset. Use EPA CEMS gross load and heat input via PUDL, with EIA-923 monthly net output and fuel and the EPA–EIA boiler/generator links via PUDL. Use EIA plant IDs in WV. Require for each year 2019–24 at least 95% of reported annual heat input in EIA steam prime mover ST, coal fuel type, and positive annual heat. Restrict to plants with at least two distinct EPA units reporting positive operating time in every study year and the same set annually. Require a crosswalk to EIA for each EPA unit in at least one year. Report multiplicity and boiler links, avoid allocating EIA totals to individual units.

Use 2019–21 calibration and 2022–24 evaluation in local fixed UTC−5 time. In CEMS sum reported heat input in MMBtu directly, gross MW times operating hours for energy in MWh. Treat gaps as absent activity, a limitation. Positive-time rows require time ≤1 and nonnegative finite heat and load, allowing zero or null load as zero only when heat is reported (flag nulls). Zero-time positive heat is included and flagged. Exclude duplicate unit timestamps, invalid positive-time months and zero output months, document losses. Require 1,000 normal calibration hours per unit. Normal hours are full hours with two immediately preceding full hours on the unit and positive heat and load. Treat other active rows as exceptional for startup, shutdown or idle operation. Include a positive heat record with zero time in that budget. Boundaries without history count as exceptional. Freeze calibration parameters before evaluating outcomes.

## Monthly upper heat model

For each unit use a linear upper bound a + bP on normal heat per hour for load P. Set b to the ordinary least squares slope on normal calibration hours, clipped to [5,12] MMBtu/MWh (8 if degenerate). Take a as the larger of zero and the nearest-rank 99th percentile of normal H−bP. This is a stress model, not a physical maximum or a 99% monthly interval. Use capacity C=1.05 times largest reported calibration MW. Allocate an additional 0.5(a+bC) MMBtu per exceptional record. The budget is additive and pooled regardless of load.

Given a fixed plant gross total G, maximize Σ(aU + bE) plus the exceptional budget, subject to ΣE=G and 0≤E≤CU for every unit. U is the reported sum of operating times on that unit. Allocate energy greedily by descending slope. This permits arbitrary fractional redispatch and relaxes chronology. A gross total over combined capacity is a support failure, not excess heat. Round no intermediate quantities. Tolerance for a strict crossing is 10⁻⁸ relative.

Primary prediction: at least one held-out plant has **two consecutive qualified months** where even 98% of reported heat exceeds the bound at up to 101% of reported gross energy (clip at capacity after validating nominal feasibility). Each month must have at least 200 reported plant operating hours, positive EIA net generation, net/gross in [0.80,1.02] and EIA total heat/CEMS heat in [0.95,1.05]. At least two eligible plants and 36 qualified plant-months required to decide. Report number of failures and full panel with exclusions. This is a conditional incompatibility test, not identification of physical degradation.

## Rivals and controls

For every qualified month compare a crude alarm (monthly gross heat rate >105% of pooled plant calibration heat rate) and the following variants of the primary bound.

- Calendar hours on every unit in place of reported U, retaining exceptional counts. For a true totals-only relaxation also allow every calendar hour on every unit the exceptional allowance. No inference that arbitrary startup is realistic.
- Use actual unit energies instead of redispatch, increasing each by up to 1%, clipping at unit capacity and marking any out-of-support case. Also evaluate the primary model with zero slack, no additive startup budget, double that budget and maximum normal residual in place of the 99th percentile, separately.
- Report EIA net heat rate and net/gross and fuel reconciliation. Stress a 5% decrease in CEMS heat and a 1% gross increase together to allow larger fuel or measurement differences. For partial hours compare raw sum of reported MW as an alternative gross proxy. Check EIA electricity-only fuel versus total fuel. Keep gross and net denominators separate.

Seek independent reproduction from calibration data and monthly unit summaries. No tuning, multiplicity-based significance or inference of a particular outage, defect or operator performance. Unknown calibration shifts, quality changes, missing data, shared stacks and imperfect plant boundaries remain competing explanations.
