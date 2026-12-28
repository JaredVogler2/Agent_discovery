# An exact conditional test for the order of last fossil detections in overlapping collection windows

*Methods note for review. Candidate venue after broader comparison with existing methods: Paleobiology.*

## Abstract

In a shared-opportunity detection model, the count of fossil-bearing windows definitely above another taxon's last detection has an exact conditional tail. The relevant number of constrained labels can exceed the count of windows visibly separated, because an intervening window carrying the opposite label could destroy the separation. We derive the tail, bound it under variable relative odds and verify it by enumeration. Under correlated sampling gaps, eight simulated horizons often yield distinct apparent endpoints despite co-persistence. In one open Antarctic collection, the exact test changed one nominal result among 1,640 ordered taxon pairs. None survived multiplicity correction. Saturation can break exchangeability even when the underlying encounter rates have a constant ratio. The analysis provides a diagnostic for sampling assumptions, without establishing an extinction chronology.

## Question and assumptions

The [Signor–Lipps effect](https://doi.org/10.1130/SPE190-p291) makes last finds unreliable endpoints. [Payne](https://doi.org/10.1666/0094-8373%282003%29029%3C0037%3AAARPOS%3E2.0.CO%3B2) specifically addressed discrete positions, and [Zimmt and colleagues](https://doi.org/10.1111/pala.12505) showed how stratigraphic architecture can generate clusters. We ask which upper detections would be unusual under shared opportunities alone.

Treat a collection window i as a closed interval [lᵢ,uᵢ] on an increasing stratigraphic height axis. Compare two taxa A and B assumed present throughout. Conditional on the full opportunity history, assume independent detections across taxa and windows, with detection odds αEᵢ and βEᵢ respectively. Positive constants α and β can differ. Nonnegative exposures Eᵢ can vary arbitrarily, vanish together or be serially correlated. Independence here is a strong assumption about field samples including overlapping intervals.

Condition on which windows are empty, joint or discordant (one taxon only). Let n be the number discordant and b the number of those carrying B. Within a discordance the odds for B versus A are β/α. Given b, every b-subset is equally probable. This law does not depend on the latent exposures, so it persists on averaging over them. If either label is absent among discordances we return p = 1. A restricted earlier-window selection is also permissible under the same conditional independence model, since the conditional labeling law still does not depend on exposure.

## Which labels are forced?

For an ordered pair define T as the number of B-only windows whose lower endpoint lies strictly above the maximum upper endpoint of an A-bearing window, counting shared detections when locating that maximum. T counts windows with guaranteed separation. If A is absent we record zero as an uninformative convention. We use only 0 < b < n for inference.

For k > 0 let c be the kth largest lower endpoint of all discordant windows, counting ties. T ≥ k exactly when every A-bearing upper endpoint is strictly below c. Indeed, k separated windows force their kth lower endpoint above every A. Conversely, if every A lies below c, all discordant windows starting at or above c must carry B. This equivalence has two consequences.

* A joint upper endpoint at or above c makes T ≥ k impossible.
* Otherwise every discordant window with upper endpoint at least c must carry B, and this suffices. Write m for the number in this fixed set.

For an observed positive T set k = T. The exact upper-tail probability is

    P(T ≥ k | statuses, b) = C(b,m) / C(n,m).

At k = 0 use one. The count m ≥ k includes windows whose lower endpoints would not establish separation but whose upper endpoints could prevent it. This explains why using k alone can be conservative. The event is defined before the labels are assigned. The discrete tail probability evaluated at the observation remains valid without a search over k.

## Allowing unequal relative opportunity

Let the B-to-A odds wᵢ among discordant positions vary with max wᵢ / min wᵢ ≤ Γ. Under conditional independence, a b-subset has probability proportional to its product of weights. Normalize the weights into [1,Γ]. For this one tail the largest probability is

    C(n−m,b−m) Γᵐ / Σⱼ C(m,j) C(n−m,b−j) Γʲ,

summing over feasible j. It is zero for m > b. Assign Γ inside the forced set and 1 outside. To see sharpness write the normalizing sum divided by the weight of successful assignments as

    Σᵣ eᵣ(1/w_inside) e_{b−m+r}(w_outside) / e_{b−m}(w_outside),

where eᵣ denotes an elementary symmetric sum. Increasing any inside weight decreases or preserves this expression. Outside, each successive ratio eⱼ₊₁/eⱼ is nondecreasing in each positive weight. Differentiation in that weight gives a numerator eⱼ²−eⱼ₋₁ eⱼ₊₁ on the remaining weights, nonnegative by log concavity. Multiplying successive ratios proves the result. The maximizer need not be the same across tails. This is a [bounded-odds sensitivity analysis](https://doi.org/10.1093/biomet/74.1.13), not an estimate of Γ.

## Exact checks and shared gaps

The [protocol](protocol.md) specified all 65,536 four-state patterns on eight windows for each of point, touching and overlapping geometries. Explicit regrouping matched the formula in 40,824 conditional tails per geometry. For eight discordances with no joint detections, enumerating all 256 extreme odds configurations for Γ = 2 matched each of 56 maxima per geometry. See [check output](check.txt).

We summed all detection histories over an eight-layer hidden Markov model. Exposure is stationary uniform on 0, 1/4 and 1, retained with probability 3/4 and otherwise redrawn independently from this distribution. The main detection odds are 2E and E. Controls redraw independently every time or hold exposure at one. The fourth model uses the original exposure process and B probability p = E/(1+E), A probability 1−(1−p)². The latter corresponds to two independent encounter opportunities for A for every one for B.

| Model | Window | A ends first | B ends first | Unconditional rejection |
|---|---|---:|---:|---:|
| Correlated | Point | .238 | .417 | .000412 |
| Correlated | Touching | .112 | .241 | .000366 |
| Independent | Point | .235 | .408 | .000125 |
| Independent | Touching | .146 | .284 | .000104 |
| Fixed | Point | .201 | .398 | .001365 |
| Fixed | Touching | .067 | .197 | .001262 |
| Saturated | Point | .198 | .438 | .000053 |
| Saturated | Touching | .088 | .253 | .000049 |

First-ending fractions condition on both taxa being observed. The remainder lacks strict separation. Rejection concerns the directed A-first test at 0.05 under the model's applicable Γ. The small probabilities reflect the short sequences and discrete tests. [Exact probabilities](simulation.csv) come from summation, without sampling error. These controls show that apparent order can arise under co-persistence even without gaps. Gaps change its distribution. Unequal detection intensity already favors one direction. At equal intensities the two directions have equal probabilities by label symmetry.

**Saturation counterexample.** B-to-A discordance odds in the fourth model are 1/(2+E), varying by a factor 4/3 across nonzero exposures. Given two discordances, one of each label, and fixed exposures 1 and 1/4 in that order, the second label is B with probability 4/7 instead of 1/2. A [post-result illustration](saturation.txt) also integrates out exposure. Conditional on a joint detection, two discordances, five empties and one of each discordant label, B takes the higher discordance with probability .506013 under saturation versus .5 under proportional odds. The simple exchangeability assumption fails even though the unconditional rejection rate in this simulation remained small.

## Field illustration

We converted positive counts to detections in [Witts et al. (2016)](https://doi.org/10.1038/ncomms11738), Supplementary Data 1, sheet B, 2006 field season on Seymour Island. We used the authors' composite heights. Of 57 taxon rows, 41 were found at least once in 58 windows wholly within [500,800) m. We compared all 1,640 ordered pairs in 44 windows wholly within [800,1007] m. These are analysis windows selected from headers, without assigning an extinction age. We excluded one formula-valued height outside both windows. [Attribution and transformations](sources.md) document the source.

| Treatment | Windows | k alone ≤.05 | Exact ≤.05 | Γ = 2 ≤.05 | Holm rejections at either bound |
|---|---:|---:|---:|---:|---:|
| Original intervals | 44 | 19 | 20 | 5 | 0 |
| Merge identical intervals | 41 | 18 | 20 | 5 | 0 |
| Use midpoints | 44 | 23 | 23 | 6 | 0 |

The main minimum p was 1/300, increasing to 4/349 at Γ=2. The registered prediction of a nominal gain succeeded once. The prediction of a Holm rejection at Γ=2 failed. All main Holm-adjusted probabilities were one. An [independent implementation](review.md) agreed on all probabilities for 4,920 comparisons across the three designs. It assigned T the number of B-only windows when A was entirely absent. This changed the bookkeeping in 414 rows per design, with p = 1 throughout those rows under both conventions.

![Windows and unadjusted tail probabilities for the only nominal gain](figure.png)

*The single nominal change.* A is **Maorites densicostatus** and B is **Pycnodonte (Phygraea) vesicularis vesicularis**. Three B windows start strictly above the highest A upper endpoint at 978 m. The third-largest discordant lower endpoint is 980 m. Columns 32 and 35 in orange must also carry B since their upper endpoints reach 980 m. With n = 22 and b = 11, using five forced labels changes the nominal tail from 3/28 to 1/57. At Γ = 2 it is 224/2871. This illustration was selected for the changed decision.

## Limitations

A narrow window of preserved occurrences may reflect ecological replacement, collection effort, rock availability, shifts of facies, stratigraphic correlation error or reworking. Duplicate and overlapping samples may share material. Merging identical windows is only a diagnostic. It need not restore independent sampling or proportional detection odds. Holm controls multiplicity under dependent tests only if individual null probabilities are valid. Neither exclusion of early absences nor shared outcrop guarantees those assumptions. No observed comparison supports a family-adjusted claim of extinction order here. The method addresses which terminal patterns require particular labels under a stipulated sampling law.
