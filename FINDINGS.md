# Findings worth a closer look

2026-12-28 UTC · Selected from [the research index](README.md) for strength of verification, relevance to a decision and clarity of the remaining uncertainty. These are AI-generated research candidates. Internal checks used separate calculations by the same model family. No external peer review, priority determination, patent clearance or real-world deployment is implied.

## 1. Which measurements are enough to validate a crystal model?

**Strongest theoretical candidate.** Two explicit interactions on a triangular lattice agree on bulk energies, forces and harmonic responses over a range of uniform deformations. They even agree on fixed-site vacancy energies and forces. Yet one interaction admits a local displacement that lowers energy at a vacancy, while the other is stable there.

A [uniform stability proof](projects/P1/uniform.md) shows that the critical model has a neighborhood of stability in bond differences independent of periodic cell size. The change occurs through a mode confined to six neighboring sites at the critical parameter. In the specified vacancy chain, a separate parameter makes three vacancies unstable even though one or two are stable. Direct differentiation, exact polynomial interpolation and independent elimination give complementary checks. The construction demonstrates a blind spot in the specified validation measurements. It does not establish how often a fitted material model fails this way.

**Next decisive check.** Test whether a small set of defect force probes distinguishes similar ambiguities in published potentials. Resolve priority relative to work on defect stability and nonunique potential fitting.

[Manuscript](projects/P1/draft.md) · [Proof](projects/P1/proof.md) · [Independent checks](projects/P1/review.md) · [Literature](projects/P1/sources.md)

## 2. How much does a solar plant's equipment list tell us?

**Strongest applied candidate.** Two layouts with the same generator and battery ratings can recover different amounts of excess solar energy. A simple calculation sorts inverter branches by storage per unit of AC capacity. A network flow argument proves that only prefixes of this order need checking under the model.

For 48 tightly coupled US rating sets in 2025, the model permitted at least a 20% difference in 22 cases at an export limit equal to AC nameplate. Only five cases met that criterion at 90% of nameplate. Ratings came from EIA. The solar day, wiring and limit were assumed. For this day, a [profile condition](projects/P3/interval.md) explains why a large gap always persisted up to full export. A different day defeats that pattern.

**Next decisive check.** Look for publicly documented inverter-level layouts, binding export limits and actual dispatch. The rating results alone cannot estimate plant losses or savings.

[Manuscript](projects/P3/manuscript.md) · [Cut formula](projects/P3/cut.md) · [Data and literature](projects/P3/sources.md)

## 3. Can three radiocarbon layers agree two at a time?

**Most instructive sensitivity result.** A synthetic example uses published IntCal20 and Marine20 curves. Each pair of layers can share a reservoir correction, yet no single correction fits all three under a common standardized marine curve shift. Reconciling all three requires a spread of at least 787/75, about 10.49 radiocarbon years, in the modeled marine errors at the specified tolerance.

With independently variable pointwise errors the original prediction failed. An exact check over 27,341 events and cells shows why the proposed contradiction cannot arise under those bands with strictly separated calendar supports. In the example, permitting a five-year difference between paired sample ages also makes the required spread zero.

**Next decisive check.** Establish which error dependence and sample synchrony can be justified for a real sequence of layers. This example supplies no evidence of historical change in any regional reservoir.

[Manuscript](projects/Q1/draft.md) · [Proof and checks](projects/Q1/review.md) · [Data and literature](projects/Q1/sources.md)

## 4. Can two corn seasons share a planting-to-emergence delay?

All 12 season pairs in the Iowa and Illinois panels admitted a shared delay distribution per pair that fit the weekly percentages exactly when delay could depend on planting week. Requiring independence from planting week ruled out five pairs at ±2 percentage points. Iowa 2019 already failed alone. The Illinois comparisons of 2023 with 2024 and 2025 each failed only when combined.

The [short proofs](projects/S1/review.md) use reported percentages and integer arithmetic. The findings depend on treating planting and emergence as shares of the same area. An additional 5% multiplicative allowance removed every contradiction in the relaxed test. Field-level dependence and its biological causes remain unknown.

[Manuscript](projects/S1/manuscript.md) · [Source audit](projects/S1/pdf.csv) · [Reproduction](projects/S1/README.md)

## 5. Can an incorrect tree-ring date withstand removing most references?

In a held-out Kaibab frame, removing the fifth of 31 widths from tree DG-012 changed a directional match to a start three years late. Neither intact segment supports that offset. With the target site excluded, the wrong date still won after any 56 of the 85 reference trees were deleted. Some removal of 57 changed the winner. A first-difference correlation check also selected the same wrong date. Searching for a gap did not fix this example.

This was a selected extreme after many artificial deletions. The earliest development frame lacked sufficient data at two sites. The result demonstrates a vulnerability of the specified checks without estimating errors in historical dates.

[Manuscript](projects/V1/draft.md) · [Integer check](projects/V1/review.md) · [Confirmation analysis](projects/V1/results1.txt) · [Additional predictions](projects/V1/extension.md)

## 6. How much pointing uncertainty can hide which star varies?

For simulated pairs separated by a quarter pixel, two candidate stars can yield identical flux and first moments in the linearized model. Under the specified amplitude and 1% quarter-to-quarter variation, the minimum pointing allowance needed for ambiguity ranged from about 0.000124 to 0.000155 pixel across 288 unsmoothed calibration cases. Independent checks used the same Kepler calibration templates. The threshold does not apply to all pixel values or establish what happened in a stellar light curve.

[Manuscript](projects/K4/manuscript.md) · [Joint threshold](projects/K4/review.md) · [Registered test](projects/K4/drift-plan.md)

## 7. Can line selection preserve a temperature signal through uncertain extinction?

For the [specified thermal mixture model](projects/M3/manuscript.md), wavelength order can protect the full log-flux distance to a single temperature. If the difference between two extinction curves changes direction at most r times, each endpoint energy must alternate with each interior energy over a subsequence of at least r+3 lines to guarantee this for the full curve class. For a narrower class such as power laws, the test is sufficient.

**Practical limit.** The registered 1.5–2.8 μm hydrogen panel fell short. The largest protected distance at the primary flux floor was 0.0211 against a target above 0.10. Extending the interval on the same catalog gave 0.2914, but nearby lines can blend. These are simulations. [Review and deletion checks](projects/M3/review.md) · [Sources](projects/M3/sources.md)

## 8. What should a wind summary keep when low speeds are omitted?

In [a masking experiment](projects/L4/draft.md) at twelve airports, retaining the prevailing sector ruled out 30 of 853 possible turns beyond 45° in 2023, missing the 5% target. In 2024 at the same sites it ruled out 41 of 820. Three bits for the magnitude of the omitted vector sum relative to its maximum ruled out 514, beating the prevailing sector at every site.

**Why the comparison matters.** Three bits for the omitted vector’s direction ruled out 493. The [site table](projects/L4/2024/release.txt) shows the magnitude advantage changes sign across sites. Omitting Los Angeles alone reverses that aggregate comparison, since magnitude led there by 42 cases. This is a post hoc check. The experiment uses artificial censoring of known measurements. [Independent verification](projects/L4/review.md)

## 9. Can a camera distinguish flicker faster than its row sampling rate?

The [two-exposure design](projects/W1/draft.md) uses the phase relationship between a light source's fundamental frequency and its second harmonic. Each frame can have its own positive gain. On 1,152 simulated signals between Fourier bins, a decoder that kept intervals around the estimated frequencies retained the true order every time and returned just one order in 1,151 cases at 16 bits. Forcing the peak bin to be exact rejected the truth 974 times. These tests assume a stationary waveform and exclude frequency bands where spectral lines approach one another.

**A simpler variant.** A second exposure lasting one-ninth of a row period can remove the need to measure the interval between frames. That variant gave 4,032 correct unique orders on 4,032 16-bit Fourier-grid simulations under both gain models. The result was selected after comparing four schedules. With fixed conversion gain at 12 bits the same test gave only 1,325 unique orders.

**Next decisive check.** Measure actual row start and integration timing, then test under photon noise, drift and clipping. Commercial cameras may lack the required timing controls. The [technical disclosure](projects/W1/disclosure.md) records public dates and limitations. [Independent checks](projects/W1/review.md) · [Exposure comparisons](projects/W1/schedules.md) · [Search log](projects/W1/sources.md)

## 10. Can two weighting conventions agree yet hide a reversal?

In [the Papunesia word-order sample](projects/Q3/draft.md), subject–object–verb led both when every language counted equally and when each family had total weight one. Changing only the Trans-New Guinea family to total weight one reversed the leader. Its 68 records all had the original leading order. In North America the smallest switch involved three families.

The difference depends on singling out particular families. No permitted rule based only on sampled family size overturned the leader in any of the five regions where the two endpoints agreed, even after one genus-preserving family split or one family merger. These are [sample sensitivity calculations](projects/Q3/review.md), with no implied preferred taxonomy or weighting of speakers.

## 11. How much do shared creases change an origami repair?

Four vertices can each fold flat and still disagree on the motion of their common edges. In [a quadrilateral loop with fixed folding modes](projects/X1/manuscript.md), a correction chosen independently at each vertex always underestimates the smallest maximum change in crease direction for an incompatible regular loop. **Twice the independent correction always suffices**, even with the central face fixed. The factor two is attained, and other examples approach one.

The [numerical check](projects/X1/arithmetic.md) bounded 424 of 427 selected mixed examples within 1% of the independent correction. The original comparison with a factor of 1.5 left one unresolved. A [separate follow-up](projects/X1/review.md) put it below 1.5, giving 375 above and 52 below. The theorem assumes an ideal hinged patch in the specified angle range. It does not address material thickness or collisions between faces.

## 12. How far apart can two gravity measurements lie within a single drop?

For the [specified vibration rejection rule](projects/Y3/draft.md), each measurement must use at least one full vibration period of center times. The maximum effective distance between measurements is known exactly from one to one and a half periods. At one and a half periods in the simulated drop, the maximum was 14.96 cm.

**The cost of separation.** The weights reaching that maximum amplify position noise. Retaining the minimum noise of a direct gradient fit under the same vibration constraint allowed only 7.43 cm. A [second calculation](projects/Y3/review.md) bounded this optimum from both sides. Even the constrained direct fit had over fifteen times the noise of the unconstrained fit. The calculation assumes independent position errors. Whether the vibration reduction justifies that penalty on an instrument remains open.

## 13. When does a survey date filter select the wrong records?

In [the US expenditure diary comparison](projects/U2/review.md), the plan was to compare successive weeks within a household while bounding effects of the common calendar. The primary transfer failed. Among valid pairs from 2006–11, 1,142 had published starts exactly seven days apart and none of their chains reached the minimum sample size.

The diagnostic uncovered a stronger concern about using those dates. Among the exact seven-day pairs only 10% to 17.7% had expenditure entries in both weeks, compared with 91.6% at other spacings. Before 2004 the exact-spacing group had over 93% with entries in both weeks. The [source definitions](projects/U2/sources.md) leave the reason for the break open. An empty week need not mean missing data.

## 14. How much of the annual food-price forecast is already known?

For [US food at home over 2009–22](projects/V2/draft.md), the published September midpoint had a mean absolute annual inflation error of 0.635 percentage points. A hindsight mixture of three frozen January paths updated with known prices achieved 0.828. Omitting 2022 reversed the midpoint advantage.

An exploratory alternative simply kept the August price index unchanged through December and rounded annual inflation to the nearest half point. Its average error was 0.244. The advantage concentrated in the earlier years and reversed under the newer forecasting method in 2023–24. This compares midpoint accuracy only. The published ranges and revision policies served additional purposes. [Independent check](projects/V2/review.md)

## 15. When can three passes distinguish wheel and rail vibration?

In a [synthetic two-axle model](projects/Z2/proof.md), three distinct phases visited in opposite cyclic orders identify the two wheel contributions. With the same cyclic order, uniqueness depends on a disk separation threshold. At tangency, the sharp inverse exponent is one third for complex amplitudes and one half for their magnitudes. Within counterrotation, [equally spaced phases](projects/Z2/design.md) maximize the worst normalized determinant.

The signal model matters. With stable relative gains counterrotation returned all 1,024 axle labels correctly both at exact wavelength matching and under the tested slip. Adding independent relative phase drift caused 149 errors among 980 decisions. These results do not validate a field diagnostic. [Independent assessment](projects/Z2/review.md)

## Further candidates

- [Monthly hiring](projects/U3/draft.md) shows why a vacancy seen at one snapshot cannot explain two separate hires in overlapping comparisons. In three industries the lower bound rose by at least five percentage points over 2016–25. None crossed that threshold in 2021–25. The assumed cap on unmatched hires matters.

- [Ocean front timing](projects/S3/draft.md) shows that a centered spatial average can switch from apparently early to apparently late as a simulated front widens. The strongest case moved from −7 to +6 pixel transit times. Real satellite coverage supplied a separate test of sampling patterns only.

- [Oscillator damping](projects/B3/draft.md) identifies sharp contradiction sizes for ordered crossing times. Three matches suffice at known gain and four with gain uncertainty. [The proof](projects/B3/proof.md) assumes one shared strictly increasing detector response. A small gain drift mimicked the weak nonlinear example.
- [Seismic timing](projects/P4/draft.md) gives an asymptotically sharp effect of event order for a designed network with drifting clocks. Field schedules and drift limits remain open.
- [Repeat counts](projects/H7/draft.md) characterizes which patterns of repeat use fit daily starts and ends when those endpoints can be paired freely. Independent enumeration matched 617,309 synthetic records. Partial linkage would change the problem.
- [GNSS layout](projects/Q2/draft.md) shows a station-ranking reversal using real coordinates and simulated motion. The reversal disappears under the shortest tested fault model.

See [open research decisions](JARED_REVIEW.md) for follow-up questions and the human contribution record.


## Acoustic absorption at a single frequency

[The spacing theorem](projects/W3/manuscript.md) gives the largest absorption difference two samples can hide within a specified angular error in measured pressure. With a 30° spacing phase and 0.5° error per run, repeated microphone swaps allow a hidden gap of 0.230. Complementary 30° and 150° spacings give 0.217 if one port is shared and 0.130 around a common midpoint. Quarter wavelength wins when available. Under the lossless model with calibrated gains, swapping achieves the same worst-case bound as knowing the channel phase. [Independent pressure checks](projects/W3/review.md) reproduced the extrema. A conservative allowance for 1 mm placement and 1% gain uncertainty removes the guaranteed advantage.

## Timing and stability checks

- [Thermal diffusivity](projects/W2/draft.md) uses three pitch comparisons from the same heating pulse profile. Joint constraints narrowed ideal intervals by a median 41.16% in 108 simulations. An unmodeled 120 µs shift at the last delay excluded truth in every case, 105 times without an empty interval.
- [Power plant accounting](projects/V3/draft.md) found no violations of a permissive heat bound across 85 qualifying months. At one plant all 19 months admitted separate exact fits, yet [three months](projects/V3/three_months.txt) force about 3.29% worst error with common residuals at fixed slopes. Separate yearly fits stay within 2%. The cause is unresolved.

## When glacier IDs imply a disappearance on persistent ice

[Swiss glacier matching](projects/AA3/manuscript.md) compared three GLAMOS inventories. On a 20 m grid, the best one-to-one match leaves **23.89 km²** of shared ice outside the matched glacier in 1973–2010 and **13.96 km²** in 2010–2016. The calculation gives each point independent freedom to change labels within 40 m along both axes in both maps. Halving grid spacing changed each share by less than .003 percentage points. A [separate scanline calculation and integer checks](projects/AA3/review.md) verified occupancy and optimization.

Counting those cells as physical retreat would confound identity changes with disappearance of mapped ice. Parent links that allow multiple descendants capture much of the first-period relationship. The comparisons share the middle inventory and do not establish a trend. [GLAMOS credits and CC BY 4.0 data](projects/AA3/credits.md).

## Why a single pottery fragment matters

[Nelson's 1916 table](projects/Y1/sources.md) shows three question marks absent from a modern numerical version. In the [six-type analysis](projects/Y1/draft.md), withholding the single questioned Biscuit fragment at the deepest level raised the number of four-level groups with a definite order for the middle pair from **27 to 73 of 210**. All 27 retained their direction. Reversing any of the original 27 required at least 36 unrestricted recodings. Thus a large reversal cost among eligible groups says little about which groups become eligible. The groups overlap and exact ordering rules are strong assumptions. This does not date the site or determine how to classify the fragment.

## What survives measurement error?

- [Shadow clocks](projects/X2/draft.md). Six ideal shadow observations at matched sidereal phases can identify a clock offset. With unknown dial orientation and tip position, 251 of 260 eligible synthetic cases admit an alternative half an hour away within ±.005 mm of a common set of observations. These are constructed examples with [independently verified poses](projects/X2/review.md).
- [Falling spheres](projects/AA1/review.md). In an inverse drag model a four-speed design comes within about 1% of the best possible exponent threshold in either direction. Allowing a small speed-dependent model discrepancy hides even a 1% exponent change. Feasibility in an instrument remains open.
- [Repeated order changes](projects/X3/repeated.md). Under a specified monotone slope constraint the largest hold error allowing k complete excursions scales as (1−log 2)/(2k). The proof supplies exact finite bounds and integer enclosures for selected k through 1000. The model is dimensionless.

## Two designs whose axial tests agree

A [weave design study](projects/AA4/draft.md) compared 297,200 balanced binary repeats in each of nine layouts. Two designs have identical modeled force curves along both axes, yet the maximum permitted shear angles are 32.95° and 40.49°. The [technical disclosure](projects/AA4/disclosure.md) specifies the two arrangements, the geometric assumptions and a physical test. Fixed ribbon width, limited slope and no slip are important idealizations. There is no measured performance advantage or patent clearance.

## Limits of compressed observations

- [Eclipse light curves](projects/AB1/manuscript.md). If a brightness transition starts with a jump to half intensity, changing one valley geometry in the model reduces the largest hidden onset shift from 20.71% to 8.16% of the transition width. For smooth profiles with nearly flat maximum slopes, the inflection point can remain poorly determined. The construction uses simulated curves.
- [Dublin sound](projects/Z3/draft.md). A high L10 alone explains 193 of 196 nominal majority calls under the stated rank, rounding and background assumptions. Three sites had unreadable archives. In a separate check on observed five-minute levels aggregated over 3,826 interior-day windows, the method identified 20 of 239 capped majorities and produced no false positives. Neither analysis identifies a particular source.

## When every pair fits and one calibration fails

The [Jülich rainfall study](projects/AB3/manuscript.md) tested 20 days with both a weighing gauge and optical drop counts. Allow each of three drop size bands a correction between two-thirds and four-thirds of its recorded amount. At 20% tolerance every pair of days admits some shared calibration. A calibration shared across all days requires 21.0033%. [Four dates](projects/AB3/certificate.txt) suffice to prove the discrepancy, independently checked from rounded totals. Narrowing the accepted velocity range moves the pooled requirement just below 20%, so the numerical verdict depends on preprocessing. Neither instrument supplies error-free ground truth.

## Designing measurements in two synthetic models

- [Optical stress](projects/AB2/manuscript.md). At .0025 cycles error, adding a color to a closely spaced set reduces worst-case stress ambiguity by 2.12 MPa more than the best reference measurement. With widely spaced colors the reference wins by 4.62 MPa. Both comparisons reverse at .010 cycles.
- [Wind-turbine alignment](projects/AC2/proof.md). Three trigger events suffice to preserve the worst-case separation of two bias hypotheses for any finite schedule in the stated reset model. Sometimes no two suffice. Independent positive and negative dead-band widths can erase discrimination.

## Can twelve collectors reveal a directional spray?

In the [irrigation model](projects/AC4/manuscript.md), an uneven spray can reproduce every circular collector reading along one ray. A transverse lobe cancels across each disk. Ten collectors at different radii plus two forming a three-direction group at 3 m can bound that lobe if its radial peak is between 2 and 4 m. The [design disclosure](projects/AC4/disclosure.md) gives the geometry. The [independent check](projects/AC4/review.md) bounds minimum distribution uniformity above .802 for the three-direction layout. The single-ray readings admit a pattern below .788. The comparison assumes identical heads, a single angular harmonic and extremely small reading errors. It has no field validation.

## Peak breadth and strain

The [diffraction study](projects/AD1/draft.md) found no exact breadth collision with opposite certified signs in its original 441 cases. A [separate construction](projects/AD1/breadth-plan.md) gives continuous unimodal peaks with identical integral breadths and opposite strain rankings. The [independent audit](projects/AD1/review.md) used exact rational enclosures to check the Fourier decisions on discrete data. Unknown tails and changing specimen-size contributions remain important limitations.

## A smaller weave with interacting bends

The [coupled-ribbon study](projects/AE2/draft.md) constructs matching repeats for every admissible rational width ratio under a model that weights each ribbon's response linearly by width. A [six-by-four design](projects/AE2/disclosure.md) retains the same 7.54° modeled shear-limit difference as the original six-by-six example. The construction allows bending interactions along one ribbon. Coupling between different ribbons, unequal material response and slipping remain open. Even changing the width weighting can distinguish the curves.

## Sampling and apparent endpoints

The [Seymour Island reanalysis](projects/AD3/draft.md) considers overlapping collection intervals. The more precise conditional tail changed one nominal comparison out of 1,640 ordered pairs. That comparison no longer passed when relative detection odds could differ by a factor of two. No comparison survived the correction for multiple tests, so the result supplies no extinction order.

## AH1 · Guaranteed order with uncertain locations

December 30 follow-up. In the [radiosonde study](projects/AH1/README.md), 24 of 169 feasible primary profiles force a second tropopause under the grid rule. Each of the 24 admits a counterexample to every proposed fixed triple. The [constructive proof](projects/AH1/alternating-extrema/proof.md) identifies the latest possible first hit for each stage and attains them together. At a cut the next lower endpoint is reachable. Reversing the sign turns that endpoint into the upper starting value for the next stage.

The [separate real-arithmetic check](projects/AH1/alternating-extrema/results/summary.json) matched 1,500 random cases, 3,888 small factorial cases and 708 archived setting rows including controls. All 330 archived latest P endpoint comparisons agreed. The field inputs were reused. The [internal review](projects/AH1/review.md) found no counterexample in 50,656 additional cases. Repeating a sign can make two individually sharp deadlines jointly impossible. Earlier work on imprecise minima and flooding covers much of the single-stage argument. The proposed contribution is the explicit multistage construction. Priority and external review remain open.

The [subsequent benchmark](projects/AH1/benchmark/README.md) reduces the calculation to repeated graph flooding with a prescribed start. Ignoring this boundary broke a step limit in 5 of the 24 forced primary doubles. A specialized flooding scan was approximately as fast as AH1. Two Z3 modes and a supplementary HiGHS formulation matched the 40-case panel. First-run HiGHS optimality claims failed an exact feasible-cost check on 36 cases. The [boundary analysis](projects/AH1/benchmark/flood_theory.md) gives a sharp condition on irregular windows and a conditional rule for arbitrary signs. The [play-operator comparison](projects/AH1/benchmark/editorial.md) narrows the originality claim further. A short algorithms note merits specialist review.

The [algorithms draft](projects/AH1/paper/AH1_IPL.pdf) gives a forward construction even when signs repeat. At a delayed hit the exact exit interval determines the next upper bound. Tracking whether that bound is attained suffices for the dates. A bounded symbolic perturbation constructs a single witness. The [5,000 planned checks](projects/AH1/paper/README.md) matched exact enumeration and direct replay, including 752 optima with at least two finite hits. The extension goes beyond the original registration. [Internal reviewers](projects/AH1/paper/review.md) narrowed the novelty claim to the explicit formulas and their composition. External review remains open.
