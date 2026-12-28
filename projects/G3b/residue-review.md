# Independent residue review · 2026-12-28 UTC

I used only residue-plan.md and the original draft.md. I could not disprove the proposed domain. The argument can be strengthened by avoiding a common covering arc for the second pattern.

Let r count the long gaps (≥2h) in each set. At r=1 the sole long gap is fixed by the short data, precluding improvement. Write c=ceil(2√k), δ=r(c−r)−k and L=h(k+1−c). Suppose the larger maximum M beats the smaller maximum m by strictly more than L. For the larger-gap pattern mark a maximal gap and define e=h(k+2−r)−M. By total length, e is the sum of short-gap excesses over h and the other long-gap excesses over 2h. Thus e≥0 and the common short-gap excess s satisfies 0≤s≤e. The smaller maximum obeys

    m < h(c+1−r)−e,     rm ≥ h(k+r)−s.

Together these give (r−1)e ≤ re−s < hδ. Consequently δ>0 and the proposed condition implies 3e<h even at equality in the parameter test. For k=m₀²−1 or k=m₀(m₀+1)−1 with m₀≥4, the only positive δ equals 1 at r=m₀ or, for the second family, r=m₀+1 too. Hence these families qualify.

Cut the first pattern at its marked gap. Each remaining step is a multiple of h plus a nonnegative excess, with total excess e. Because h divides the period, every ordered difference in this pattern has residue in [0,e] or [h−e,h−1]. Identical lag support forces every difference in the second pattern into the same residue set. Under 3e<h a common arc follows by lifting relative to any observed residue into [−e,e]. The extreme lifted separation ≤2e cannot reach h−e, hence is ≤e. At 3e=h the three residues 0,e,2e defeat this argument. If using lifts, short steps have excess ≤s≤e and so round to h, even across the chosen cut. Long steps round to at most h(c−r) by the strict bound on m. Telescoping then gives 2k≤(k−r)+r(c−r)=2k+δ−r, impossible.

## Stronger sufficient test for separate evaluation

It suffices that every positive δ satisfy **2δ ≤ r−1**. Then 2e<h. For any long step in the second set we have both the residue restriction above and length strictly below h(c+1−r)−e. There is no permitted length strictly between h(c−r)+e and h(c+1−r)−e. Therefore every such step is ≤ h(c−r)+e. No global lifting or winding assumption is needed. Sum actual short lengths h(k−r)+s and this upper bound on the r long lengths. This yields

    h(r−δ) ≤ s+re ≤ (r+1)e < hδ(r+1)/(r−1).

But (r−δ)(r−1) ≥ δ(r+1) is exactly 2δ≤r−1 for positive r. Contradiction. This proof uses the same strict improvement premise and handles h=1 and e=0. The stronger condition is an exploratory derivation, with no new experimental checks performed here. It suggests testing the families m₀²−a and m₀(m₀+1)−a for larger a subject to the condition at every r, especially off-center r.
