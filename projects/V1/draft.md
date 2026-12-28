# A wrong tree-ring date can survive removal of most reference trees

*Research note for consideration in Tree-Ring Research. AI-generated draft pending human review.*

## Abstract

How much does a stable reference panel protect against a missing ring in the target? We artificially deleted one measurement from each of a set of short, previously dated ponderosa pine series, withholding every tree from the target site. In one confirmation case the winning start moved from 1895 to 1898. That false date remained unique after **any 56 of 85 reference trees** were removed, after any one reference site was removed, and under a separate correlation comparison. Searching for a gap improved start recovery overall but left this example wrong and compromised many intact controls. Both later calendar frames passed coverage. One earlier frame did not, leaving the planned two-panel test incomplete. These are stress tests conditional on archive dates and scoring rules.

## Why test reference stability?

Missing rings are a recognized [crossdating problem](https://doi.org/10.1007/s10584-022-03424-w), including in [highly sensitive series](https://doi.org/10.1016/j.dendro.2008.05.002). [Short samples](https://doi.org/10.1016/j.dendro.2020.125679) and [automated alignment](https://doi.org/10.3959/trr2024-9) pose related challenges. A common check is to ask whether any one reference dominates a comparison. That check cannot detect a structural error shared across all comparisons with the same target. We quantify the size of this failure in a deliberately simple directional score. We make no claim about error rates in COFECHA or professional dating. [Search record](sources.md).

## Data and challenge

[O'Neill, Fulé and Hofstetter](https://doi.org/10.3390/f14030444) sampled six Kaibab ponderosa pine sites in 2019, taking one core per tree. We used archived annual total widths in [NOAA collections AZ618–AZ623](metadata.csv), retaining zero widths and requiring 60 complete years per frame. We withheld the target's entire site. All dates are relative to the archive. A deletion here erases a recorded width and joins its neighbors, which need not reproduce the biology of a locally absent ring.

The [protocol](protocol.md) required at least six trees per site and frame. In the 1760–1819 frame, two sites had only three. That frame is exploratory and the development panel is incomplete. The 1820–1879 frame passed. After the [development checkpoint](development.md), we extracted 1880–1939 and 1940–1999. Both met coverage. These later blocks use different years, potentially on the same trees.

Within each frame, the target is a 31-year sequence starting 15 years after the first frame year. For each start offset −14 through +14, sum the products of aligned successive-change signs across all target transitions and all reference trees. An unchanged width contributes zero. This specifies how flat years enter the score, a known [issue in directional measures](https://doi.org/10.1016/j.dendro.2015.03.003). Every reference has equal weight. A date must win strictly. Check stability separately after removing each reference tree and after removing each reference site. The 31-year sample and its first 30 years must both date correctly and stably under both checks before admission.

For each admitted target remove one width in turn at every interior index q=1,…,29 (first index zero). Offset 0 aligns the original prefix. Offset +1 aligns the suffix. A unique winner outside these two is called unrelated, meaning it agrees with neither intact segment's calendar assignment. Ties are kept separate. For a second score, try every interior gap at each start, omit the one transition bridging it and shift all subsequent comparisons by one year. All candidates have 28 scored transitions. Maximize over gap location before selecting the best start. Tied gap positions are allowed within a winning start.

## Exact removal threshold

Against each rival r let dᵢ(r) be reference i's score for the winner minus its score for r. For any fixed number m of deletions, the smallest possible remaining margin against r is the sum of the N−m smallest dᵢ(r). This follows by replacing any larger retained advantage with an omitted smaller one. Minimize over all rivals. The first m permitting a nonpositive margin is the deletion radius. Equivalently, sort advantages decreasingly and find the shortest prefix whose sum covers the original margin. A radius of 57 means that 56 arbitrary deletions leave the result unchanged. No independence assumptions enter the calculation.

## Findings

| Frame start | Complete trees | Pass intact controls | Deletions | Unrelated | Stable to every tree omission | Stable to every site omission |
|---|---:|---:|---:|---:|---:|---:|
| 1760, exploratory | 51 | 26 | 754 | 245 | 158 | 78 |
| 1820 | 86 | 42 | 1,218 | 652 | 528 | 304 |
| 1880 | 101 | 87 | 2,523 | 897 | 774 | 468 |
| 1940 | 87 | 28 | 812 | 434 | 337 | 191 |

The last two columns count only unrelated winners. All site-stable unrelated winners also passed the tree check here. The 468 and 191 confirmation cases involved 69 and 27 targets respectively. Restricting deletions to indices 10 through 20 left 254 and 124 such cases. A [post hoc check](narrow.txt) deleting only the narrowest positive interior width per target (earliest in a tie) gave 18/87 and 6/28 cases passing both stability tests. The original development coverage failure precludes claiming the planned two-panel replication.

### A direct counterexample

For Dog Canyon DG-012 the target starts in 1895. Removing the 1899 measurement (580 μm, interior median 890 μm) produced a +3 winner. A gap search also returned +3. With 29 of the 85 references left, the smallest possible total margin was +2. With 28 left it reached −2 against +10. An [independent scalar calculation](worst.txt) verified both values. This was the largest deletion radius in its frame. Other frame maxima were 13 (1760, FR-014, index 10, +7), 42 (1820, DG-016, index 16, +9) and 27 (1940, DG-018, index 15, +4).

![Upper chart shows clean and perturbed date scores. Lower chart shows the minimum score margin after arbitrary reference removals.](radius.png)

### Does agreement across statistics help?

After development we [registered](extension.md) two additional existence predictions for the later frames together. Five cases in the 1880 frame passed the site check and survived every deletion of up to half the references. None did so in 1940. The greatest radius fractions were 57/85 and 27/73.

For a second test we summed Pearson correlations of first differences over reference trees. We required margins above 10⁻⁹ on the summed scale, both intact controls to pass under both methods, and the same unrelated winner to survive all single-tree and single-site checks under both methods. There were 110 and 31 such cases, including DG-012 at index 4. Four of the five half-panel cases passed this second test. We rechecked qualifying margins with 50-digit decimal arithmetic, finding a minimum above 0.0749. Across all challenges the two full-panel winners agreed 1,574 and 490 times, disagreed 935 and 318 times and had 14 and four ties, respectively. No correlations were undefined. Both extension predictions passed.

### The cost of assuming a gap

Among tree-stable unrelated winners the gap search recovered 691/774 and 176/337 correct starts in the confirmation frames, versus 79 and 158 remaining unrelated. Thus the recovery prediction held on confirmation. Only 112 and 33 of those recovered starts included the correct missing index among optimal positions. Across all deletions, correct starts increased from 1,149 to 2,277 and from 204 to 434, but 66 and 93 initially correct starts were lost. On intact 30-year controls already known to date stably, forcing a gap displaced 12/87 and 24/28 correct starts. Wholesale gap insertion can therefore be costly. See [all transitions](confusion1.csv).

## Interpretation

The strongest failure was selected by exhaustive search. Repeated deletions overlap, reference sets overlap, and sites share regional climate. The large difference in control eligibility between confirmation frames also changes the population being challenged. These counts cannot estimate a field error probability. The operational lesson is narrower. A stable reference vote tests sensitivity to reference membership. It cannot by itself validate the assumption that every target transition represents one year. Independent evidence on ring boundaries remains important before accepting or repairing a date.
