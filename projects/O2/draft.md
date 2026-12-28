# How many hidden crossings matter for the longest low-oxygen layer?

Research note for methods review • Candidate venue *Limnology and Oceanography: Methods*. Authorship and submission remain undecided.

## Abstract

A sparse oxygen profile can miss threshold crossings whose contribution to maximum layer thickness varies greatly. We derive the shortest and longest possible runs of low-oxygen cells given a cap on hidden crossing pairs and describe all attainable lengths as a union of integer intervals. We thinned two P18 occupations from 2 to 100 dbar and calibrated on the earlier occupation. Among 104 later stations with at least one sampled value below 60 µmol/kg, a cutoff based on the longest run alone covered 99 with mean width 131 dbar. Calibrating on all hidden pairs covered all 104 with mean width 575 dbar. A linear interpolation residual interval averaged 98 dbar and covered 93. The target cutoff was zero at 100 dbar spacing but rose to one at 50 dbar, tripling mean width. The transfer is an example of discrete calibration instability. Deterministic bounds depend on the sampling and crossing assumptions, and calibration on one occupation cannot guarantee coverage on another.

## Question and prior work

Pacific mapping of oxygen-deficient zones must contend with sparse measurements and gridding errors [1]. Space-time geostatistics can predict regional hypoxic thickness and volume [2]. Here the target is the longest consecutive low run within a single measured pressure interval, a different quantity from total low thickness and from the extent of near-anoxic water. Two profiles matching every sparse sample can have very different maxima. Can one constrain the maximum while allowing unseen changes that leave it intact?

Regular-language constraints can represent binary completions with transition costs [3]. A general solution could track the last bit, current run and record maximum across every grid cell. We exploit a simpler structure in the sampled gaps. We also use the nested prediction set construction [4] to compare two scores on repeated sections. The rank rule and the general idea of constrained sequence completion are established tools.

## Data and registered analysis

[P18 calibration and transfer protocol](protocol.md) was frozen at 3d4772e before examining oxygen rows. We used [two public CCHDO CTD Exchange archives](sources.md) [5]. From 179 calibration casts (33RO20071215) we excluded four with missing grid values and five with invalid records. From 213 later casts (33RO20161119) we excluded two incomplete casts. Each station contributes the lowest numbered eligible cast, leaving 169 and 210 stations. We required a unique reading at every even pressure 100 through 1000 dbar, WOCE pressure and oxygen flags 2 and nonnegative oxygen. These restrictions may exclude difficult profiles.

Each of 451 grid cells contributes 2 dbar including both endpoints, hence the maximum index is 902 dbar. Low means oxygen strictly below 60 µmol/kg, an operational threshold. The target Y is the number of cells in the longest low run, zero when absent. We thinned to ten readings spaced 100 dbar apart. This simulation compares processed CTD measurements on the same cast. It excludes sensor differences between real bottle and CTD sampling. Windows can truncate a layer, and pressure spans do not directly measure depth in meters.

## Sharp envelopes

Let T count transitions in a binary sequence. For full string z and sampled subsequence b including both endpoints, define K = (T(z) − T(b))/2. Each gap contributes a nonnegative integer since crossing parity is determined by its two observed endpoints. Let L(k), U(k) be the extreme attainable Y among completions with K ≤ k.

**Minimum.** Group consecutive sampled lows into blocks, breaking at sampled highs. Within a block, gap interiors may separate successive observed lows only by spending at least one pair. A gap without missing cells cannot be cut. Merge such glued lows into indivisible units. For each partition obtained with at most k cuts, take the maximum inclusive span from first through last low of any part, or zero without parts. The smallest such maximum equals L(k). Every completion induces such a partition, giving a lower bound. Conversely fill uncut low-low gaps low and all other interiors high. This pays exactly one pair per cut and attains the chosen maximum.

For a candidate cap t reject units longer than t. Repeatedly take the longest prefix of remaining units in each block with span ≤ t. No valid first part can contain more units. Removing that prefix from any valid partition leaves a suffix partition using at most the original part count minus one. Induction proves that greedy minimizes the number of parts, so the minimum required cuts are the sum of parts minus one per block. Binary search on t gives L(k).

**Maximum.** Fill every gap touching an observed low entirely low. This costs zero pairs and maximizes each component containing a sampled low, since observed highs still separate components. A hidden component in a gap touching a low cannot exceed this construction. A gap bounded by two highs can supply its entire interior only for k≥1, and then one pair suffices. Taking the maximum over these possibilities gives U(k).

## From envelopes to attainable lengths

This [registered follow-up](sets-plan.md), frozen at 364f511 after the primary outcomes, concerns gaps in the interval of candidate lengths. Consider a component attaining the maximum and call it the selected run. Every selected run has one of two forms.

1. It contains a nonempty consecutive group of sampled lows. Its shortest possible length is their inclusive span. Extend on each side up to the next observed high, excluding that high. If the next observation is low outside the group, reserve one unsampled high separator next to it and charge one pair for that side. Reject if there is no space for a separator. At a grid endpoint no further extension is possible. All lengths between minimum and maximum are possible by distributing the extension across the two sides.
2. It lies entirely in one gap. Its length ranges from one through the gap interior size minus one reserved high cell per low endpoint. Charge one pair for high-high or mixed endpoints and two for low-low. These are the costs of an isolated low run after subtracting the observed transition. Discard empty ranges.

For each candidate, the outside sampled prefix and suffix include the observations immediately beyond the run. Use the minimum formula separately on these sequences. Over all allocations of the remaining budget to the two sides minimize the larger of their two minima, taking zero for empty sequences. Raise the candidate's lower endpoint to this value, discarding empty or over-budget cases. Take the union of these integer intervals, adding zero exactly when all samples are high.

To see necessity, the selected run fixes the required cuts and the residual sequences cannot have greater maxima than its length. For sufficiency choose minimizing outside completions and realize any retained length using the extensions above. Fill all leftover cells in the boundary gaps high. This adds only the charged crossings, separates both outside solutions and respects the requested maximum. The construction uses at most quadratically many candidate groups in the number of samples, with separate minimization per group. At zero budget the interval is full because each low block can extend continuously in integer steps into its neighboring mixed gaps while other blocks stay minimal.

Enumerating every full record and endpoint-inclusive schedule at lengths 2–9 and every budget 0 through record length gave 124,656 distinct sample-pattern, schedule and budget checks. Both extreme and exact-set formulas agreed throughout. Holes occurred in 79 of 10,048 equally spaced and 21,968 of 114,608 irregular cases. These counts weight schedules and budgets by enumeration, without implying empirical prevalence.

## Calibration and transfer

The total-pair score is K. Define S as the smallest k with L(k) ≤ Y ≤ U(k), and E as the smallest k with Y actually attainable. By construction S ≤ E ≤ K. Thus for the same rank, S can never give a larger cutoff than K. The empirical questions are whether this reduces width strictly and at what cost in misses.

Within each group defined by at least one sampled low versus none, take the ceil(0.90(m+1))-th smallest calibration score among m stations. Use the closed envelope at the frozen cutoff for K and S. For the linear baseline interpolate oxygen at all grid cells before thresholding, calibrate the same rank of absolute run error and clip the resulting symmetric interval to unrestricted extrema. [Calibration](cut.csv) was checkpointed at 05a0039 before transfer. The sole primary prediction required smaller mean width for S than K and ≥85% S coverage on later stations with sampled lows. Spatial dependence and cross-year processing changes limit inference. We report realized fractions and spatial sensitivity, without claiming exchangeability.

## Results

At 100 dbar spacing the primary group had 77 calibration and 104 test stations. The calibration rank was 71. Only 53 calibration profiles had K=0, but 74 had S=0. The respective cutoffs were 2 and 0. The linear absolute error cutoff was 30 cells. [Independent review](review.md) reproduced primary endpoints.

| Method | Later covered / 104 | Mean width, dbar |
|---|---:|---:|
| No crossing restriction | 104 | 758.9 |
| Calibrate K | 104 | 575.2 |
| Calibrate S | 99 | 131.0 |
| Zero extra pairs | 99 | 131.0 |
| Linear residual interval | 93 | 97.8 |

The primary conjunction passed with 95.2% coverage and 444.2 dbar less mean width. The zero-budget envelope exactly matched S. Among later stations 72 had K=0, indicating that many hidden changes still left the target inside this envelope. Linear point estimates had bias +7.35 dbar and mean absolute error 29.08 dbar. Omitting each consecutive latitude fifth left S coverage between 78/83 and 82/84 with width 114.5–155.9 dbar. This omission analysis cannot account for shared section-wide errors. All 106 later stations without a sampled low had zero target and both calibrated envelopes collapsed to zero.

![Coverage counts, widths and exact length exclusions](figure.svg)

*Figure 1.* Upper bars compare synthetic spacing of 100 and 50 dbar on P18. Shorter intervals can cost coverage. The lower strip shows lengths for an all-low sparse pattern at the finer spacing.

**Finer sampling.** At 50 dbar spacing, 69 of 77 calibration stations with a sampled low had S=0, below the same rank of 71. Thus S rose to one. Mean later width grew to 407.4 dbar with 104/104 covered. The fixed zero-budget width fell to 64.2 dbar with 96 covered, while the linear residual interval gave 87.0 dbar and 99 covered. The target cutoff jump explains why recalibrating overwhelmed improved spatial resolution. These are separately calibrated analyses. They do not imply a disadvantage from observing more data.

**Threshold and measurement sensitivity.** At 20 µmol/kg the later sparse-low group gave 82/91 covered by S at 152.9 dbar versus 88/91 at 148.0 dbar by linear residuals. Seven of 119 all-high sparse profiles contained an undetected low run. Shifting only the primary sparse oxygen readings by +2 or −2 µmol/kg gave S coverage 98/104 and 92/104 respectively with widths 131.9 and 124.4 dbar. Moving interior samples 2 dbar deeper gave 99/104 at 131.0 dbar. None changed the primary group membership. With +2 even unrestricted envelopes missed three, showing the consequence of label mismatch.

**Exact lengths.** E equaled S in every evaluated unperturbed profile. In the finer later sparse-low group, using exact sets at cutoff one removed 234 of 21,290 candidate lengths summed across stations without changing coverage. The 26 all-low sparse records each lost nine candidates. To verify this count analytically, number cells 0 to 450 and observe every 25th. Any break at budget one leaves two boundary runs separated by one high segment confined to a single gap. The best balanced split yields minimum 226 cells since the center at 225 is sampled low. A boundary run of length divisible by 25 would require an observed cell high next to that run. Conversely each nonmultiple y from 226 through 450 is attainable with a single high at index y. The intact length 451 is also possible. This excludes 250, 275, …, 450. At the primary K cutoff two the exact sets removed only 26 of 30,015 candidates. At the primary S cutoff zero they removed none. The gain in exactness was small.

## Interpretation

For the tested P18 window, treating all hidden crossings as equally relevant to the longest layer was conservative. The target-specific interval retained more possible lengths than a linear residual baseline on average and covered six additional later stations at primary spacing. It cannot certify a new profile without assumptions on labels and the crossing budget. Dense measurements share errors with the thinned samples and two occupations leave geographic transfer unresolved. A useful next test would fix the rule before comparing independently measured bottle and CTD profiles under explicit pressure and sensor error allowances. No operational threshold or sampling recommendation follows from these casts.

## References

1. Kwiecinski & Babbin. [A High-Resolution Atlas of the Eastern Tropical Pacific Oxygen Deficient Zones](https://doi.org/10.1029/2021GB007001).
2. Matli & Obenour. [Trends and drivers of hypoxic thickness and volume in the northern Gulf of Mexico, 1985–2018](https://doi.org/10.1371/journal.pone.0302759).
3. Demassey, Pesant & Rousseau. [A Cost-Regular Based Hybrid Column Generation Approach](https://doi.org/10.1007/s10601-006-9003-7).
4. Gupta, Kuchibhotla & Ramdas. [Nested conformal prediction and quantile out-of-bag ensemble methods](https://doi.org/10.1016/j.patcog.2021.108496).
5. CCHDO Hydrographic Data Office. [CCHDO Hydrographic Data Archive, Version 2026-12-01](https://doi.org/10.6075/J0CCHBHY). [Individual files, cruise credits and use terms](sources.md).
