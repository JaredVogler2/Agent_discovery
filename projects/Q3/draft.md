# Selective family weighting can reverse a regional word-order plurality that survives every monotone size rule

*Methods note for consideration in Linguistic Typology. AI-generated draft pending domain review.*

## Abstract

Papunesia has 145 SOV and 115 SVO records among 297 WALS records naming a specific dominant order. SOV leads under equal record weights and equal family totals. Giving Trans-New Guinea alone a total weight of one flips the result to SVO. However, **every** weighting based only on sampled family size retains SOV if larger families receive no greater weight per record and no less total weight. The minimum normalized lead is 20. In all five macroareas whose two endpoints agree, positive margins persist under every individual genus-preserving family split and every single family merger. This deterministic exercise describes a linguistic sample. It estimates no speaker or population prevalence.

## Question and data

[Large-area sampling](https://doi.org/10.1075/sl.13.2.03dry), [genealogical coverage in WALS](https://doi.org/10.1515/lity.2009.006) and [genealogical control](https://doi.org/10.1524/stuf.2008.0022) motivate testing how far a result depends on which families are downweighted. We distinguish family-specific interventions from uniform rules that depend only on the number of records in a family. These are sensitivity models. Neither is assumed to recover a true distribution. The [prior work screen](sources.md) leaves open whether related calculations have been reported elsewhere.

We used Dryer's [order of subject, object and verb](https://wals.info/chapter/81) in [WALS CLDF v2020.6](https://doi.org/10.5281/zenodo.23010827). S, O and V denote subject, object and verb. One of 1,376 records bore the nongenealogical family label “other”. We excluded it. Among the remaining 1,375, the [registered](protocol.md) six-order analysis retains 1,186 and tests the 189 with no dominant order separately as a seventh category. Units are WALS IDs. All family sizes and votes are local to the source macroarea. All regions exceeded 30 records and three families.

## Exact tests

**Independent choices.** Against a fixed rival, write dᵢ for the number of records for the initial leader minus those for the rival in family i, with nᵢ records. The initial margin M is the sum of dᵢ. Each family may move its per-record weight from 1 to any value down to 1/nᵢ. The most it can reduce the margin is max(0,dᵢ(1−1/nᵢ)). Sort these gains descending. The first prefix with sum at least M breaks uniqueness. The first exceeding M displaces the leader. This is exact because no k changes can do better than the k largest gains, and their simultaneous endpoints realize that bound. Minimize over all rivals and check the resulting scores against every order. When all families instead move a common fraction λ from equal records toward equal family totals, the margin is affine in λ. A positive initial margin M and nonpositive final margin E give the first tie at M/(M−E) for that pair.

**Size-only rules.** Normalize w(1)=1. For consecutive observed sizes n<m, require

    n/m ≤ w(m)/w(n) ≤ 1.

These constraints make per-record weights nonincreasing and family totals nondecreasing. Include size one even if absent. Let c(n) be the sum of dᵢ at size n. At the largest size initialize V(n)=c(n). Moving down to each preceding n with next size m, compute

    V(n)=c(n)+min(V(m), (n/m)V(m)).

V(n) is the minimum tail margin per unit w(n). With w(n) fixed the optimized remaining cost scales linearly in the next weight, so its minimum uses one endpoint of the allowed ratio. This proves the recurrence by induction. Negating the counts yields the maximum as well. The calculation is rational and requires no grid. An [independent linear program](review.md) reproduced the six regional minima numerically.

## Results

| Macroarea | Records / families | Initial → equal-family leader | Fewest families to displace | Smallest size-rule margin |
|---|---:|---|---:|---:|
| Africa | 331 / 26 | SVO → SOV | 2 | −2.177 |
| Australia | 52 / 15 | SOV → SOV | impossible | 5.016 |
| Eurasia | 278 / 27 | SOV → SOV | 4 | 15.029 |
| North America | 121 / 33 | SOV → SOV | 3 | 12.941 |
| Papunesia | 297 / 43 | SOV → SOV | 1 | 20.000 |
| South America | 107 / 44 | SOV → SOV | impossible | 15.853 |

Minimum counts to end uniqueness equal the displacement counts in this primary table. Africa changes under common interpolation at λ=9,682,400/9,798,241≈0.98818, with a tie at that value. Elsewhere both endpoints agree. The primary prediction of a selective reversal within three changes passed twice. In North America changing Uto-Aztecan, Siouan and Hokan makes VSO the leader. In Papunesia all 68 Trans-New Guinea records in this extract are SOV. Their total weight falls from 68 to one, reducing SOV from 145 to 78 while SVO stays at 115. This intervention leaves the larger Austronesian group at unit per-record weight, violating size monotonicity. The stricter prediction of a reversal under a size-only rule failed everywhere the endpoints agreed.

![Papunesia margin under common and selected changes, with the exact size-rule lower bound](weights.png)

## Alternative grouping

With WALS genera inside families the smallest selective displacement counts rise to 18 in Papunesia, 11 in North America and 11 in Eurasia. Africa becomes immune within the specified independent weight bounds. Including “No dominant order” in the family analysis changes the Australian initial leader to that category. In North America downweighting Siouan alone lets that category overtake SOV. Full [regional tables](regions.csv) give tie and displacement counts separately.

Matching to [Glottolog 5.2](https://doi.org/10.5281/zenodo.15525250) retained 1,155 of the 1,186 six-order records with an eligible exact identifier and classifiable root or isolate. We kept the original macroareas and IDs, including repeated Glottocodes. In the [matched crosswalk](crosswalk.csv), seven WALS families in Papunesia have multiple Glottolog roots and one root spans multiple WALS families. Under root grouping the smallest displacement counts change from 2 to 3 in Africa, 4 to 7 in Eurasia and 3 to 4 in North America. Papunesia still needs one, now Nuclear Trans New Guinea. The two impossible regions remain so. Regional leaders under both endpoint rules are unchanged between matched groupings.

## Can a single split overturn the size-rule result?

After observing the original counts we [registered a sensitivity analysis](split-plan.md) on the same records. Split any one WALS family into two nonempty groups without dividing its genera. For smaller daughter size a and larger size b, let d be the original family count difference and x the smaller daughter's difference. Their contribution is

    d w(b) + x [w(a)−w(b)].

The coefficient of x is nonnegative. For every attainable a, a subset-sum table over genera can therefore keep only the smallest x. Start with size zero, difference zero. For each genus update the minimum at each size by either excluding it or adding its size and difference to the corresponding previous state. Reoptimize the size rule for every such pair and every rival. This covers all possible splits without enumerating their full list. The merger control combines each pair of families and repeats the calculation.

| Macroarea | Possible single splits | Minimum margin after a split | Minimum after a merger |
|---|---:|---:|---:|
| Australia | 12 | 4.349 | 3.118 |
| Eurasia | 132,651 | 14.029 | 14.029 |
| North America | 235 | 11.883 | 11.883 |
| Papunesia | 2,199,023,386,733 | 16.485 | 19.000 |
| South America | 204 | 14.853 | 14.853 |

The predicted size-rule reversal after a split failed. In Papunesia the exact worst split margin is 1,121/68, attained by an Austronesian division of 26 and 119 records. The conclusion is limited to one split or one merger at a time.

Conversely, eliminating Papunesia's *selective* single-family reversal needs at least three groups when refining Trans-New Guinea alone. Any two-way split leaves a group of at least 34 SOV records, enough to remove 33 votes from a lead of 30. The [explicit three-way partition](split.txt) into 23, 23 and 22 preserves genera and leaves a minimum margin of eight after any single-family correction. These partitions are mathematical stress tests without a proposed genealogical interpretation.

## Limits

Rank changes can depend on missing order codes, repeated documentation, alternative geographical boundaries, disputed family labels and dependence within or across regions. Neither arbitrary selective weighting nor the two size constraints model those processes. The extremal results are conditional on the released sample. They make no claims about independent evolutionary events or the languages spoken by a randomly sampled person.
