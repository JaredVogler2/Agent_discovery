# What annual reliability tables can tell us about repeated long interruptions

*Methods manuscript for review. Potential venues include Electric Power Systems Research and Reliability Engineering & System Safety. No submission or authorship decision.*

## Abstract

How many accounts must have experienced repeated outages? In an annual ledger with freely assignable customer records and no timestamps, durations give no improvement over frequency alone on the minimum ordinary repeat count. We obtain a more informative answer for the maximum number that could have experienced two interruptions each lasting at least a specified duration. A simple bound combines overlapping exclusions of major days and supply losses. An exact finite solver uses the common structure of two binary count and duration tables and a bounded number of arithmetic operations. For 581 eligible utility-state rows from the U.S. Energy Information Administration (EIA) 2024 archive, the eight-hour upper bound improves on frequency alone by at least five percentage points in 535 rows and on pooled duration and frequency by at least one point in 105. The bounds describe possible assignments of records. They do not measure actual repeat exposure.

## Motivation and question

[Worst-served customer analysis](https://doi.org/10.1049/cp.2009.0722) and studies of [outage disparities](https://arxiv.org/abs/2210.13781) motivate going beyond system averages. Annual reliability files may be available when account-level histories are inaccessible. [EIA Form 861](https://www.eia.gov/electricity/data/eia861/) provides three overlapping sets of system averages under the IEEE method. Each contains the average number of sustained interruptions per customer (SAIFI) and average total minutes interrupted per customer (SAIDI). The sets cover all events, events without major event days (MED), and events excluding high-voltage supply losses with major days retained. Their intersection is absent.

A service point can experience multiple interruptions. The aggregate record count includes each instance. The individual service points are unobserved. We ask what follows from these summaries alone under the model below, using first a simple bound and then a finite sharpness calculation related to [contingency-table bounds](https://arxiv.org/abs/1401.1397).

## Model and methods

Consider N service points and C freely assignable interruption records, each with duration strictly greater than five minutes. Treat the two classification labels as given. The ledger has no timestamps, duration caps, event identities or spatial coherence requirements. This relaxes a physically scheduled year. At fixed C the minimum number of accounts with two or more records is 0 when C≤N and 1 otherwise. Give everybody one record if possible and concentrate the excess. This construction holds regardless of a feasible label or duration assignment. The maximum is min(N,⌊C/2⌋). If no account can receive more than 12 interruptions, the minimum becomes max(0,⌈(C−N)/11⌉) when C≤12N. This scenario illustrates dependence on extra assumptions.

For a threshold T define g=T−5 and group excess minutes X as the group's total customer minutes minus five times its count c. Each long interruption requires at least g excess minutes. Thus u=min(c,X/g) caps the number of long records. Compute u for all records as a pooled benchmark. Also sum u across each of the two binary classifications. Let U be the smaller sum. The split upper bound on repeated long accounts is

    min(N, floor(U/2)).

It cannot exceed the pooled counterpart. A high-frequency group with little excess time cannot use a different group's minutes. Despite overlap between the classifications, this bound is sharp in the population limit. In finite ledgers where each positive group count is at least two and excess is positive precisely on active groups, reserve one undesignated record per active cell, assign threshold-duration records within remaining row and column capacities, and distribute residual minutes. This gives a feasible solution at most two accounts below the bound.

**Exact follow-up.** The construction sometimes left small gaps, motivating a [separately registered calculation](extension.md). The count and excess tables each have one free cell. Write their intersection values as integer n and real x=qg+r, with integer q and residue 0≤r<g. Holding the residue fixed, cell counts depend on n and whole threshold units on q with identical signs. Thus the shortfall from labeling every record long depends only on n−q. Checking changes in cell support and threshold multiples gives a bounded number of candidate differences. [The proof](proof.md) treats strict positivity, equality and empty cells, including cases where no joint ledger exists.

**Data and screening.** We used the 2024 [archived workbook](https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip), Reliability_States, IEEE fields only. We rounded using the three-place display format, reconstructed integer counts by nearest SAIFI times N, ties upward, and used SAIDI times N as nominal minutes. Counts must agree to within 0.0005 per account. We required nonnegative counts and excess in all four one-way groups, with the same positive support and no singleton groups. CAIDI, minutes per interruption, served only as a ratio diagnostic since it may be derived. A row is a utility-state observation. We did not weight by customers or impute incomplete rows.

**Sensitivity.** For each reported SAIDI and SAIFI take a closed interval ±0.0005, then ±0.005, clipping below zero. Bound each excluded group's range by interval subtraction. For a lower bound on the pooled cap use lower frequency and lower minutes minus five times upper frequency in the two terms of u, clipping excess at zero. For an upper bound on each split contribution reverse these choices. Apply N and account floors. The resulting lower bound on the improvement holds for compatible inputs within the boxes. It can be conservative because endpoints need not coincide. These are display scenarios, not confidence intervals. The primary threshold is eight hours per interruption. Other thresholds were specified as sensitivity checks.

## Results

Of 971 rows covering 908 utility IDs, all utility-state keys were distinct. Missing fields or unusable denominators excluded 371 rows. Another two failed count rounding, and 17 failed nominal margin checks. The remaining 581 met the theorem conditions. All 2,000 available CAIDI comparisons across 712 rows passed the interval ratio check. Incompatible nominal reconstructions can reflect reporting conventions or rounding. They do not establish utility error.

In 399 eligible rows reconstructed interruptions exceeded accounts. The median lower bound for ordinary repeat exposure was 0.00112% across eligible rows. With the hypothetical cap of 12, the median rose to 4.51%. No row exceeded the capacity of that scenario.

![Split and pooled caps for repeated long interruptions](outages.png)

**Figure 1.** Each point represents one eligible 2024 utility-state row. The diagonal denotes equal upper bounds. The bar chart counts nominal improvements after flooring capacities to whole service points. Source data from U.S. Energy Information Administration, Form EIA-861, December 2025 workbook.

| Hours each | ≥5 pp over frequency | ≥1 pp over pooled | MED tighter | Loss tighter | Tie | Exact cap one account lower |
|---:|---:|---:|---:|---:|---:|---:|
|2|267|210|236|84|261|19|
|4|483|207|268|21|292|58|
|8|535|105|136|9|436|112|
|12|553|67|88|6|487|133|

The primary median reduction from the frequency cap was 38.92 points. The median additional improvement over pooled was zero. At eight hours the respective threshold counts were at least 534 and 105 under ±0.0005, and 531 and 101 under ±0.005. These results support the [registered predictions](protocol.md). The separate exact analysis showed a one-account reduction in 112 primary cases and agreement in the other 469. The main table keeps the initial comparisons intact.

An [independent review](review.md) obtained 534 nominal improvements against frequency before account floors. Row 248 had a 4.9887-point improvement before floors and exactly 104/2080, or five points, after them. The reviewer reproduced both conventions and verified all 2,324 exact witness allocations.

**Computational checks.** Exhaustion of 271,453 discrete lists and 950,750 account assignment trials verified the initial bounds. The discrete duration alphabet need not realize all continuous ledgers. For the exact solver a second algorithm enumerated cell counts and designations and checked continuous intervals for 25,935 sets of margins. All matched. Of the 3,977 feasible sets, 2,352 permitted fewer than ⌊U⌋ long records.

## Discussion

These reports constrain how many accounts *could* have experienced two long outages. An upper bound can rule out a proposed exposure rate. It cannot identify which accounts were affected, recover the joint classifications or show that exposure was common. Gaps in the simple split formula were small for these reports. The finite calculation is more valuable for small counts and exact feasibility checks.

The results assume common denominators, consistent nested exclusions within each binary classification and a sustained threshold over five minutes. Current [instructions](https://www.eia.gov/survey/form/eia_861/instructions.pdf) support this reading, but individual reporting practices may differ. The nominal analysis selects complete compatible rows, and no national representativeness is claimed. MED labels are not reconstructed from daily totals. Actual records must respect outage timing, restoration and shared infrastructure. In particular one account cannot accumulate unlimited minutes within a year. The negative result for ordinary repetition holds only in the stated ledger. Field validation would require customer-level histories with matching reporting conventions.

[Proof and algorithms](proof.md) · [References and search limits](sources.md) · [Reproduction](README.md)
