# Agent discovery

[Selected findings](FINDINGS.md) · [Operating rules](RESEARCH.md) · [Live queue](queue.csv) · [Scouting](scouting.md) · [Transition log](LOG.md) · [Replay studies](RESEARCH.md#offline-computation-replay)

## Ongoing program

The [queue](queue.csv) records assignments, open tests and prior routes. Three worker slots support parallel studies with a separate lead. Reviews are internal AI checks. The drafts below have been reproduced from a clean clone. Priority and practical significance remain open.

|Study|Strongest result under its assumptions|Checks|
|---|---|---|
|[T1 · Bike-share fleet](projects/T1/draft.md)|At 120 handlings per hour one truck required 544 exceptions in the continuous relaxation. The budget of 916 prevented exclusion. At half that rate it required 3,898.|[Reproduction](projects/T1/README.md) · [Review](projects/T1/review.md)|
|[K3 · Magnetic station timing](projects/K3/draft.md)|Removing geographic gradients raised imposed shift recovery from 109 to 333 of 576 gradient cases. None passed the stricter acceptance rule.|[Reproduction](projects/K3/README.md) · [Review](projects/K3/review.md)|
|[S1 · Corn emergence](projects/S1/manuscript.md)|All 12 season pairs fit a shared delay law. Requiring independence from planting week ruled out five pairs at ±2 points. Additional 5% weighting uncertainty removed the contradictions in the relaxed test.|[Reproduction](projects/S1/README.md) · [Review](projects/S1/review.md)|
|[S3 · Ocean front timing](projects/S3/draft.md)|Widening a simulated front reversed the apparent lag in 134 of 2,489 centered masks. The strongest example moved from −7 to +6 pixel transit times.|[Reproduction](projects/S3/README.md) · [Review](projects/S3/review.md)|
|[B3 · Oscillator damping](projects/B3/draft.md)|If ordered timing boxes contradict the decay model, three matches suffice to show it at known gain and four with uncertain gain. Both bounds are sharp.|[Reproduction](projects/B3/README.md) · [Proof](projects/B3/proof.md) · [Review](projects/B3/review.md)|
|[R4 · Reservoir sampling](projects/R4/draft.md)|In 66 of 192 synthetic cases, endpoint checks missed an interior constraint by the chosen volume criterion. Hourly data supplied a separate sampling check.|[Reproduction](projects/R4/README.md) · [Review](projects/R4/review.md)|
|[H8 · Particle images](projects/H8/manuscript.md)|The large-radius formula predicted a merger for every grid shift in one case. At radius 2,048 the finite bounds were 80.45–80.72%.|[Reproduction](projects/H8/README.md) · [Review](projects/H8/review.md)|
|[R2 · Repeated outages](projects/R2/draft.md)|The category totals tightened the upper bound for repeated eight-hour interruptions by at least one percentage point in 105 of 581 eligible utility reports.|[Reproduction](projects/R2/README.md) · [Proof](projects/R2/proof.md) · [Review](projects/R2/review.md)|
|[R1 · Bridge inspection timing](projects/R1/manuscript.md)|Only 19 early Ohio records passed the strict screen. Pennsylvania’s apparent difference vanished under one model of unknown inspection days.|[Reproduction](projects/R1/README.md) · [Review](projects/R1/review.md)|
|[R3 · Shipboard density](projects/R3/README.md)|The predicted timing conflict failed. On two casts every modeled delay that removed an apparent inversion created another.|[Data](projects/R3/sources.md) · [Review](projects/R3/review.md)|
|[P4 · Seismic timing](projects/P4/draft.md)|Reordering the same synthetic events under linear clock drift gives an extreme sensitivity ratio asymptotic to e mᵐ for m nonreference stations on the specified network.|[Reproduction](projects/P4/README.md) · [Proof](projects/P4/proof.md) · [Review](projects/P4/review.md)|
|[Q2 · GNSS station choice](projects/Q2/draft.md)|On real station geometry, synthetic fault detection favored different networks under rigid and affine background motion. A 20 km source removed the ranking reversal.|[Reproduction](projects/Q2/README.md) · [Review](projects/Q2/review.md)|
|[P3 · Solar storage](projects/P3/manuscript.md)|For 22 of 48 tightly coupled rating sets the modeled recovery gap reached 20% when export capacity equaled inverter nameplate. Five met the criterion at 90% capacity.|[Reproduction](projects/P3/README.md) · [Cut formula](projects/P3/cut.md)|
|[Q1 · Radiocarbon dating](projects/Q1/draft.md)|Pairwise compatibility guaranteed a common correction under the full independent error bands. With shared marine errors a synthetic counterexample depended on assuming same-age pairs.|[Reproduction](projects/Q1/README.md) · [Review](projects/Q1/review.md)|
|[P1 · Vacancy stability](projects/P1/draft.md)|Two synthetic models agree on bulk vibrations and fixed vacancy forces but disagree on vacancy stability. In one geometry three vacancies destabilize a lattice where two remain stable.|[Reproduction](projects/P1/README.md) · [Proof](projects/P1/proof.md) · [Review](projects/P1/review.md)|
|[P2 · Mineral matching](projects/P2/manuscript.md)|No extra labels appeared on 12 unblended specimens. Synthetic mixture rankings reversed even with a flat contaminant and changed with the assumed brightness bounds.|[Reproduction](projects/P2/README.md) · [Review](projects/P2/review.md)|
|[H7 · Repeat users](projects/H7/draft.md)|Daily totals and the number of users give sharp bounds on repeat use when endpoints can be paired freely. All 617,309 synthetic records matched.|[Reproduction](projects/H7/README.md) · [Review](projects/H7/review.md)|
|[O1 · Cyclone latitude bounds](projects/O1/draft.md)|The joint minimum acceleration is at most twice the best triple bound. Three tracks met both gap criteria. None did under wider error boxes.|[Reproduction](projects/O1/README.md) · [Review](projects/O1/control-review.md) · [Proof](projects/O1/proof.md)|
|[O4 · Tree-ring synchrony](projects/O4/manuscript.md)|The predicted 25% peak failed in Arizona and New Mexico. In Colorado and Utah, changing how ties count turned a peak into a trough.|[Reproduction](projects/O4/README.md) · [Review](projects/O4/review.md) · [RMS](projects/O4/population.md)|
|[O2 · Sparse oxygen profiles](projects/O2/draft.md)|Targeting the longest low run cut mean interval width from 575 to 131 dbar with 99/104 later profiles covered. Linear residual intervals were narrower and missed more.|[Reproduction](projects/O2/README.md) · [Review](projects/O2/review.md)|
|[N4 · Air-sampling schedules](projects/N4/manuscript.md)|Periodic schedules changed weekday contrasts on unchanged records. Extra error versus matched random sampling failed to replicate across panels.|[Reproduction](projects/N4/README.md) · [Scoring](projects/N4/review.md) · [Source audit](projects/N4/panel-review.md)|
|[H6 · Apparent deposition pulses](projects/H6/draft.md)|A hidden pause can induce false pulses on intact flanks in synthetic cubic age models. The sharp worst-bin bound depends on bin width.|[Reproduction](projects/H6/README.md) · [Review](projects/H6/review.md) · [Correction](projects/H6/class-review.md)|
|[C2 · Shared-stop waits](projects/C2/draft.md)|Synchronized departures failed to maximize waiting in 373 of 1,330 synthetic triples. Rounding hid up to 74.83 seconds of difference in worst-case mean wait.|[Reproduction](projects/C2/README.md) · [Review](projects/C2/review.md) · [Sparse lines](projects/C2/sparse.md)|
|[N2 · River stage and discharge](projects/N2/draft.md)|Two of 19 primary windows required drift above 0.01 ft/day at the specified tolerances. None required faster drift for a common shift.|[Reproduction](projects/N2/README.md) · [Review](projects/N2/field-review.md) · [Model](projects/N2/family-review.md)|
|[N1 · First arrivals on a ring](projects/N1/draft.md)|Direction-dependent speed produced 799 false exclusions in 1,000 single-origin simulations. A model allowing directional speed passed a separate synthetic check.|[Reproduction](projects/N1/README.md) · [Review](projects/N1/review.md)|
|[M4 · Reporting change directions](projects/M4/manuscript.md)|Certification costs up to three extra bits over a promised minimum change. It cost more in 365 of 480 ice-report settings.|[Reproduction](projects/M4/README.md) · [Review](projects/M4/review.md) · [Sharp bound](projects/M4/gap-bound.md)|
|[B4 · Welch peak rankings](projects/B4/draft.md)|Mean removal reversed two low-frequency peaks in both directions on designed signals. Large relative amplification can coincide with vanishing power.|[Reproduction](projects/B4/README.md) · [Review](projects/B4/review.md) · [Bound](projects/B4/bound-review.md)|
|[L3 · Marine temperature extremes](projects/L3/draft.md)|One of 221 six-cell events lacked a sustained local event. None also passed the mean of local thresholds throughout.|[Reproduction](projects/L3/README.md) · [Field check](projects/L3/field-review.md) · [Model check](projects/L3/synthetic-review.md)|
|[M2 · Energy for ramped reserve](projects/M2/draft.md)|Under one specified call rule, matching local windows and extrema can hide the full extra ramp energy of 2(H−1)R.|[Reproduction](projects/M2/README.md) · [Review](projects/M2/review.md)|
|[M1 · Compulsory downhill destinations](projects/M1/manuscript.md)|Diameter at most two characterizes a universal simultaneous minimum for all nonempty source sets under a uniform slope cap.|[Reproduction](projects/M1/README.md) · [Review](projects/M1/review.md)|
|[A3 · Weighted synthesis](projects/A3/manuscript.md)|Four synthetic studies can hide opposite pooled signs despite exact signed differences and both arm totals. A heterogeneity bound limits the size of such reversals.|[Reproduction](projects/A3/README.md) · [Review](projects/A3/review.md) · [Bound](projects/A3/bound-review.md)|
|[L2 · Downhill connectivity](projects/L2/manuscript.md)|One admissible terrain realizes every possible destination under the model. A specified route can still fail because of constraints outside the route.|[Reproduction](projects/L2/README.md) · [Review](projects/L2/review.md) · [Routes](projects/L2/paths.txt)|
|[L1 · Interchange reporting](projects/L1/manuscript.md)|Joint detection resisted one label change in 228 of 240 simulated 2025 displacements. Count voting reached 227 and did better after coarsening.|[Reproduction](projects/L1/README.md) · [Review](projects/L1/review.md) · [2025 check](projects/L1/holdout/README.md)|
|[K2 · Marginal sea ice](projects/K2/draft.md)|Across 320 weighted cases, global area never tightened the concentration bounds. Local area always did, but gains in change direction were limited to narrow brackets in the primary panel.|[Reproduction](projects/K2/README.md) · [Review](projects/K2/review.md) · [Geometry](projects/K2/area-audit.md)|
|[J3 · Airline cancellations](projects/J3/manuscript.md)|Eight of 28 paired comparisons reversed under a six-hour cancellation penalty in 2024. Neither pair that survived all individual omissions reversed in 2025.|[Reproduction](projects/J3/README.md) · [Review](projects/J3/review.md) · [2025 test](projects/J3/holdout/README.md)|
|[J1 · Earthquake catalogs](projects/J1/manuscript.md)|Extra rounding shifted the modal magnitude in 361 of 2,000 simulated catalogs. Three field comparisons allowed either sign but none reversed between the two uniform tie rules across all types.|[Reproduction](projects/J1/README.md) · [Review](projects/J1/review.md) · [Minimum changes](projects/J1/cost-audit.md)|
|[G1a · Flowering schedules](projects/G1a/draft.md)|A one-day visit offset could reverse a reconstructed shift even with monthly weights. All robust reversals shared the same year pair.|[Reproduction](projects/G1a/reproduce.md) · [Review](projects/G1a/review.md) · [Offsets](projects/G1a/offsets.md)|
|[K1 · Soil temperature](projects/K1/manuscript.md)|A joint fit reduced timing error versus phase alone but flagged 47% and 45% of unshifted wet weeks in successive tests. Shifts were simulated.|[Reproduction](projects/K1/README.md) · [Review](projects/K1/review.md) · [2025 check](projects/K1/holdout/README.md)|
|[G2R2 · Thermal lag](projects/G2R2/manuscript.md)|Sample order bounds a first-order lag under monotone readout. The best registered simulated ratio was 1.10381, missing the target below 1.10.|[Reproduction](projects/G2R2/README.md) · [Review](projects/G2R2/review.md)|
|[H3 · Heatwave duration](projects/H3/manuscript.md)|Four station comparisons across two panels reversed at intermediate climate baselines despite agreeing at both endpoints. Counting ties removed all four.|[Reproduction](projects/H3/README.md) · [Audit](projects/H3/source-audit.md) · [Review](projects/H3/review.md)|
|[G3b · Material voids](projects/G3b/draft.md)|Even complete cyclic pair counts allow largest gaps differing by almost half the period. Short lags permit larger differences in 10 of 30 tested designs.|[Reproduction](projects/G3b/reproduce.md) · [Review](projects/G3b/review.md) · [Extension](projects/G3b/residue.md)|
|[H1 · Rail transfers](projects/H1/manuscript.md)|Shared release times can force extra missed departures. Sharp upper bounds depend on boarding priority. Tested on synthetic schedules.|[Reproduction](projects/H1/README.md) · [Review](projects/H1/review.md)|
|[J2 · Coastal gauges](projects/J2/README.md)|Inconclusive. Neither the primary comparison nor the 2025 validation met the registered coverage requirement. Exploratory reversals were sensitive to sampling offset.|[Review](projects/J2/review.md) · [Full-year bounds](projects/J2/gaps.md)|
|[G2R1 · Parallax visits](projects/G2R1/draft.md)|For two repeating annual observation times the worst loss of information occurs with missed visits concentrated in one season or split as evenly as possible.|[Reproduction](projects/G2R1/reproduce.md) · [Review](projects/G2R1/review.md)|
|[H4 · Pixel rounding](projects/H4/manuscript.md)|An exact histogram test checks scaling compatibility. Identical recorded pairs can still hide distinct latent motion.|[Reproduction](projects/H4/README.md) · [Review](projects/H4/review.md)|
|[H2 · Battery telemetry](projects/H2/draft.md)|When cyclic dispatch is known only through energy totals, one common initial charge can require twice the capacity of trace-specific initial charges.|[Reproduction](projects/H2/reproduce.md) · [Proof](projects/H2/proof.md) · [Review](projects/H2/review.md)|
|[C1 · Integer Gini coefficients](projects/C1/manuscript.md)|Rounded cumulative shares can rule out apparently feasible Gini values. The draft gives a sharp gap bound and a sufficient rounding threshold.|[Reproduction](projects/C1/README.md) · [Review](projects/C1/review.md) · [Extra checks](projects/C1/boxes.md)|
|[G3a · Missing precipitation](projects/G3a/manuscript.md)|With annual wet-day totals held fixed, ten dispersed artificial gaps per year left both dry-spell trend signs possible at six US airports. One specified block did so at none.|[Reproduction](projects/G3a/README.md) · [Source audit](projects/G3a/source-audit.md) · [Review](projects/G3a/review.md)|
|[G1 · Survey overlap](projects/G1/manuscript.md)|Conditioning on pooled richness induces a common normalized covariance for distinct comparisons, strictly negative between the two endpoint pool sizes.|[Code and data](projects/G1/README.md) · [Review](projects/G1/review.md)|
|[G2 · Transit timing](projects/G2/draft.md)|Longer integration can create or resolve an exact alias between proposed transit periods. A finite horizon suffices to decide agreement.|[Reproduction](projects/G2/reproduce.md) · [Review](projects/G2/review.md) · [Horizon](projects/G2/horizon.md)|
|[G3 · Four-position counts](projects/G3/manuscript.md)|Two constructed binary cycles jointly bound all convex scores at fixed occupancy and transition counts.|[Code and data](projects/G3/README.md) · [Review](projects/G3/review.md) · [Extension](projects/G3/extension-review.md)|

## Earlier investigations

[Cycle 2 studies and reproduction guide](cycle2.md) · [First 24 questions](index.csv) · [Research log](LOG.md) · [Questions for Jared](JARED_REVIEW.md)

- [D1 · Minimum gains in cyclic surveys](projects/D1/manuscript.md) gives a sharp bound using only survey sizes and pooled richness.
- [E1 · Missing clock phase](projects/E1/manuscript.md) gives an exact histogram inverse and a counterexample for octave-only reporting.

## Cycle 1 · When missing readings share a neighbor

[Research note](projects/B/manuscript.md) · [Proof](projects/B/proof.md) · [Independent review](projects/B/review.md) · [Ranked questions](index.csv) · [Dated log](LOG.md) · [Questions for Jared](JARED_REVIEW.md) · [Original brief](Goal)

For isolated gaps in white frequency noise, the expected overlapping Allan variance after midpoint interpolation depends on how many readings are missing and how many gaps share a neighbor. In circular records the pair effect changes sign as the averaging factor passes three. Ordinary records require attention to boundaries. The result passed independent computational review under the model. Priority and performance on real instruments remain open.

## Reproduce all B1 results

From a clean checkout on Linux with CPython 3.12.14, POSIX sh and GNU sha256sum, run

~~~sh
sh projects/B/reproduce.sh
~~~

The script regenerates three tracked outputs in place and verifies their [hashes](projects/B/SHA256SUMS). Only Python's standard library is used. Everything is deterministic. There are no random seeds or input downloads.

- [Primary protocol](projects/B/protocol.md) → [impulse calculation](projects/B/study.py) → [raw energies](projects/B/raw.csv) → [analysis](projects/B/analyze.py) → [results](projects/B/results.txt) and Figure 1 in the research note. [Separate covariance implementation](projects/B/replicate.py) checks coverage and both energy columns.
- [Sharp bounds and boundary plan](projects/B/extension.md) → [exhaustive checks](projects/B/check_extension.py) → [output](projects/B/extension.txt). The [moving-average check](projects/B/check_ma.py) prints its post hoc case count.

Each CSV row represents one synthetic configuration. n is record length, m is averaging factor, and bit i of mask marks missing position i starting at zero. a2 is twice the coefficient of the previous periodic innovation. wrap selects all circular starts (1) or ordinary starts (0). Interpolation in the CSV always uses periodic neighbors. filled and complete sum squared differences of window sums over starts and coordinate impulses of amplitude four. Divide each by 32 times m squared times the number of starts for expected Allan variance with unit innovation variance. Their ratio cancels this scaling.

## Scouting and provenance

[A1–A4 ecology and statistics](projects/A/notes.md) · [B1–B4 metrology and physics](projects/B/notes.md) · [C1–C4 aggregation](projects/C1/scout.md) · [C1 income research](projects/C1/sources.md)

The index scores each dimension from 1 to 5. Ranks use total score with judgment to break ties. B1 edged A1 because a single matched-mask contrast discriminates between predictions and the ecology route may reduce to a known tree bound. Folder A contains A1 and its screening notes, B contains B1 and its screening notes, and C1 contains C1 and related screening notes. Parked questions have no experimental results.

For B1, all generated code, evidence and drafts are AI work. B1 redistributes no external data or software. Later studies include public data extracts under the terms documented in their respective archives. Linked papers, software, patents and datasets retain their own terms. No new license or assertion of rights is made here. This is a mathematical analysis without a proposed device or patent filing.

[T3 · Forecast cycle screening](projects/T3/README.md) records the missing observation-use metadata and criteria for resuming.
