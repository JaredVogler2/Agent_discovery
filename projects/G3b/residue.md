# Exact void contrasts beyond square occupancies

The original results motivated the [verification plan](residue-plan.md). Before tests, 24bd942 corrected its largest-gap formula by summing compulsory lengths.

**Proposition 3.** Set c = ⌈2√k⌉ and p = ⌊c/2⌋. If 3[p(c−p)−k] ≤ p−1, the full maximum equals L = h(k+1−c) at N = 2hk for every integer spacing h ≥ 1. This includes k = m²−1 and k = m(m+1)−1 whenever m ≥ 4. In these families c equals 2m and 2m+1 respectively, p equals m and the bracket equals one.

The expression 3[r(c−r)−k]−(r−1) is maximized over integer r at p, by taking its consecutive difference 3(c−2r−1)−1. Thus 3δ ≤ r−1 for δ = r(c−r)−k. The [independent proof](residue-review.md) now gives the upper bound, and [Proposition 2](draft.md) supplies the matching construction.

Run `python3 -B residue.py` here and compare with [the transcript](residue.txt). The closed test agreed with maximization over r through k=10,000. Of 9,999 values, 3,399 passed and 3,201 of those were nonsquare with a positive short-data gap at h=c. The code also checked both stated families within range, all nonempty residue subsets through modulus 16 and 864 candidate step adjustments from 105 slack cases. These checks concern proof conditions. Only the earlier enumeration tested actual full-data optima.

Fifteen subsets violated the covering assertion at equality, including three equally spaced residues modulo three. This does not disprove equality outside the criterion.

## Prospective check of the reviewer extension

The reviewer suggested replacing 3 by 2 in the criterion. Before inspecting additional numerical outcomes, require agreement of the closed test and all r through k=50,000. Test every feasible strict-improvement slack value with h=1 through 30 and k=2 through 120, using the actual maximum integer length under the permitted residue constraint. Require that the sum with the remaining short gaps is always less than N. Require a case beyond the earlier criterion. Failure of any check prevents adopting this extension.
