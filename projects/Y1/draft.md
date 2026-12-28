# One questioned fragment changes which San Cristobal assemblages can be ordered

Methods and replication note for review. [Registered study](protocol.md), [historical extension](extension.md), [data and references](sources.md), [replay](README.md).

## Abstract

How many classifications would have to change to reverse two assemblages in every feasible frequency seriation? We require an edited table to admit an order, preserve every sample size and respect a stratigraphic orientation anchor. Among 210 four-level subsets of Nelson's San Cristobal midden, 27 admitted exact unimodal orders for six noncorrugated types. All 27 placed the deeper middle member first. Reversal required 36–107 unrestricted recodings and was impossible with changes confined to three color variants of Type II. These margins depend on strong selection. Withholding a single Biscuit fragment marked with a question mark in the 1916 source admitted another 46 quartets without reversing a previously forced pair. Robustness of an accepted comparison and robustness of its eligibility answer different questions.

## Question and evidence

[Deterministic frequency seriation](https://doi.org/10.1371/journal.pone.0124942) orders assemblages so each type's relative abundance rises then falls, permitting ties. [IDSS](https://github.com/clipo/idss-seriation) addresses subset solutions and sampling uncertainty. [Statistical seriation](https://arxiv.org/abs/1607.02435) addresses estimation under noise. Here the perturbation is a counted number of adversarial transfers between categories. A possible upset leaves open whether another admissible ordering still supports the initial direction.

Our [primary data](Nelson.csv) came from the archdata example based on [Nelson 1916](https://doi.org/10.1525/aa.1916.18.2.02a00010). We excluded corrugated ware, using Biscuit, Type I, red, yellow and gray Type II and Type III. All ten levels had positive retained totals. A second analysis combined the three Type II categories. The ten levels give 210 overlapping quartets per scheme. In each, A, B, C, D designate descending depths from deepest to shallowest. Only A preceding D is prescribed, conditional on superposition. A and D can occur inside the order. The order of B and C is withheld. Disturbance and arbitrary excavation levels limit any chronological interpretation.

## Exact editing problem

An order is admissible when no type has a strict valley on any ordered triple. If a sequence rises after a strict fall it has such a triple, so this condition includes long plateaus. Every admissible order has an admissible reflection before orientation. We retain the 12 permutations placing A before D. We classify each table as infeasible, ambiguous in B versus C, or forcing one direction. Only forced cases enter the edit analysis.

Given counts X and edited counts Y with row sums Nᵢ unchanged, the cost is half their entrywise absolute difference summed over all cells. Every move removes exactly one unit and adds one. Pairing losses and gains within each row attains the bound. A possible reversal admits at least one opposite order. A forced reversal additionally rules out all initial-direction orders. The second condition alone would accept infeasible tables.

The [integer model](optimize.py) compares two type counts by the sign of NⱼYᵢₜ−NᵢYⱼₜ. A valley is the conjunction of two strict comparisons against the middle. A Boolean disjunction requires at least one opposing permutation free of valleys. For forced reversal every initial-direction permutation must contain a valley. All witnesses were rescored by permutation. A [separate mixed-integer calculation](peaks.py) minimized changes for each of 510 opposite orders by selecting a rise-to-fall transition for each type. This supplies the possible lower bound. Verified forced witnesses at the same cost then prove equality for the observed tables.

**When can ambiguity occur?** Two linear orders differing beyond reflection must disagree on the middle member of some triple. To see this, the endpoints never occur in the middle of a triple. Choose the same endpoint first in both orders, reversing one if necessary. Any discrepancy in remaining pair order changes a middle in a triple with this endpoint. The anchor excludes pure reflection. If y and z can both be middle with third row x, then in any type where y<z one needs x≤y, and where z<y one needs x≤z. These conditions also suffice for both triple orders. If no coordinates tie, summing the minima gives less than one, contradicting the unit sum of x. Thus some frequencies must agree. For totals Nᵧ,N_z any common frequency is a multiple of 1/gcd(Nᵧ,N_z), so coprime totals permit only zero or one. A tie can occur at zero and does not by itself imply ambiguity.

## Primary results

|Coding and forced direction|Quartets|Minimum–maximum edits|Median edits|Median share of retained counts|
|---|---:|---:|---:|---:|
|Six types, B before C|27|36–107|68|11.69%|
|Pooled, B before C|44|5–107|40|6.44%|
|Pooled, C before B|14|3–10|4.5|0.62%|

The other 183 and 152 quartets respectively had no order. No initially ambiguous cases occurred. All 27 six-type cases retained their direction after pooling. For 22 of these, margins were identical across codings. Four rose and one fell. Much of the lower pooled median reflects the additional quartets. Dropping one level at a time from the census gave six-type medians of 36–94 and pooled medians of 10–52.5. These ranges measure sensitivity to shared levels. The quartets are not independent replicates.

The minimum sample prediction passed. The predicted strict separation between possible and forced reversal **failed for all 85 informative coding–quartet combinations**. Equality is not a property of the method. Among all 1,296 synthetic four-row tables with two fragments per row and three categories, 492 forced a direction. Direct enumeration of all edited tables agreed with both optimization targets. Of these cases, 420 had costs (1,2), 24 had (2,3) and 48 had (1,1).

For example, at depths 10,7,6,5 the initial order is ABCD. At depth 7 change the six counts from (10,40,91,20,15,0) to (10,4,91,29,28,14). The resulting order ACBD is the only anchored solution. The [witness file](witnesses.jsonl) and independent lower bound give cost 36. Those transfers are formal interventions. No evidence supports that specific reclassification.

## Historical follow-up

The [printed table](https://archive.org/download/jstor-660598/660598.pdf) on p.166 marks three individual entries “1?” at depths 9 and 10 in Biscuit and depth 6 in Type III. The numeric export reproduces the counts, omitting these qualifiers. Nelson cautioned against relying on individual values, described Biscuit as chronologically unhelpful and presented the three Type II variants as contemporary. We used the observed bottom sample of eight inches without extrapolation.

We tested all eight patterns of retaining or withholding the three marked fragments and recomputed denominators. A separate restriction retained the original denominators but allowed transfers among Type II colors only. All 27 original six-type cases resisted any number of such transfers. Every opposing order already violates an unchanged column, with [162 recorded blocking triples](color.jsonl).

![Three levels obstruct an order, coverage by coding and the distribution of reversal costs](summary.png)

**Figure 1.** A shows relative frequencies normalized by their maximum among depths 10,9,8. Each level is lowest in one column, excluding it as the middle of this triple. B compares keeping all marked entries with withholding the depth 10 entry. Six and four types retain Biscuit, five and three omit it. Four and three combine Type II colors. C compares unrestricted edit costs on the original informative subsets.

|Types|All marked entries retained, forced quartets|Depth 10 Biscuit withheld|Maximum length, retained → withheld|
|---|---:|---:|---:|
|Six|27|73|5 → 6|
|Four|58|110|6 → 7|
|Five|109|109|7 → 7|
|Three|156|156|8 → 8|

A [full enumeration](history.py) and an independent [subset recursion](prefix.py) agreed on the 32 scenario summaries. No treatment ordered all ten levels. No quartet switched between opposite forced directions across inclusion scenarios within a fixed coding. Both predicted sensitivities, quartet status and maximum length, occurred. The three original six-type longest sequences were 9,8,7,6 followed by 1, 2 or 5. Withholding the marked depth 10 fragment extended each by putting 10 first.

**Mechanism observed after enumeration.** All 46 added six-type quartets had deepest member 10 and next-deepest member j=9 (28 cases) or 8 (18). For any shallower member k, placing 10 in the middle of 10,j,k fails on Type II red, placing j in the middle fails on Biscuit, and placing k there fails on Type I. These strict inequalities are [checked directly](summarize.py). For example Biscuit shares at 10,9,8 are 1/70, 1/111 and 2/171. Withholding the depth 10 entry makes the deepest retained assemblage pure Type I. The Biscuit obstruction vanishes. Enumeration establishes which complete quartets now work. This change in eligibility does not contradict the large fixed-total reversal costs.

## Limitations

Exact unimodality is restrictive. It ignores uncertainty in sampling, typology, deposition and fragment dependence. A question mark may mean more than one thing. Withholding is a sensitivity choice, not a correction. The historical comparison followed inspection of the primary results and was registered separately. The numerical findings concern this table under these conventions. Robustness to approximate unimodality and independent contexts should be tested before broader use. A short methods or replication note for *Advances in Archaeological Practice* or *Journal of Archaeological Science: Reports* would need archaeological review and fuller prior-art comparison.
