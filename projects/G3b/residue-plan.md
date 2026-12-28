# Residue argument • follow-up plan • 2026-12-28 UTC

The [original design](protocol.md) and its 30 results are known. This is an exploratory proof idea with a new verification grid. Let c be the least integer at least twice the square root of k. For every r with δ = r(c−r)−k positive, require 3δ ≤ r−1. Predict that the full maximum equals L for every h when this test passes, in particular for k=m²−1 and k=m(m+1)−1 with m≥4.

If a pair beats L, write its larger gap as h(k+2−r)−e. Then (r−1)e < hδ from the smaller maximum and total short-gap excess. Thus 3e<h. Except across the largest gap, the first pattern advances by h or 2h plus errors totaling e. Its residues modulo h fit in an arc of length e. All pairs of residues in the second pattern are consequently within circular distance e. When 3e<h this should force a single arc as well. Round the second pattern using this arc, telescoping the endpoint errors. Predict an impossible total length.

## Verification before adoption

- Seek flaws in the inequalities, especially rounding short gaps, wrapping around the cut, r=1 and strict equality at the boundary. Request a fresh check of the claimed extension.
- Compare the parameter test against direct integer bounds for k=2 through 10000, checking both proposed families there. Require at least one nonsquare case with a positive short-data gap.
- Exhaust all nonempty residue subsets modulo h for h=1 through 16. Compare actual minimum covering arc length with pairwise diameter under the proposed strict condition. As a negative control, require failure with equality 3e=h somewhere.
- For h=1 through 12, k=2 through 45 and every r, exhaust integral slack e permitted by strict improvement and the short-count bound in the claimed domain. Independently check the rounding inequalities for every possible short or long step and lifted residue difference. Fail on any exception. These are necessary-condition checks, not an exhaustive search of patterns. No general equality claim outside this domain.
