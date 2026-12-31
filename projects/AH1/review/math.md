# Mathematical referee report on the AH1 alternating extrema theorem

I checked `JaredVogler2/Agent_discovery` on `main` at `05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32`. I read `projects/AH1/blocks-plan.md` and `protocol.md`, reconstructed the argument independently, and then inspected `alternating-extrema/proof.md` at that revision. Line numbers below refer to the proof.

**Verdict.** The theorem is correct under its stated hypotheses. In particular, one profile can attain all returned first hits and fail the first missing stage. The proof uses the global envelopes correctly. I recommend a small change to the choice of the perturbation for the linear time assertion. I have assessed the mathematics only. Priority and computational replication require separate checks.

## Audit of the submitted proof

1. **Envelopes, lines 9–25.** Nonempty closed feasibility and finite tight coordinate bounds give compactness even when some original boxes are unbounded. In each transformed coordinate system, boxes and difference inequalities are closed under finite componentwise minima and maxima. Consequently both extremal vectors are feasible. For a chain, forward interval propagation gives exactly the values reachable from the left. Intersect each such interval in the backward pass with the values that reach the next interval. Every surviving value then has a compatible prefix and suffix. This argument depends on the chain structure.

2. **Deadlines, line 27.** For any one profile let r be its rightmost minimum on [a,b]. Its value is at most M_b by evaluating the profile at an index attaining the minimum upper bound. Later sites through b are strictly higher. Every remaining site in its window lies in [b+1,b+w]. The cut inequality therefore gives a hit at r with the required tie convention. Starting a stage earlier cannot remove this witness. Induction proves existence and the upper bound for every returned stage on every profile.

3. **Construction, lines 29–35.** Expanding the recurrence gives v_i = min over a ≤ k ≤ i of U_k − (i−k)δ. In particular M_i − nδ ≤ v_i ≤ M_i. Both terms in the recurrence are at least v_{i−1} − d_{i−1}, and v_i ≤ v_{i−1}. The vector v respects the edge bounds even when it violates a box. Taking its maximum with L fixes the boxes, preserves the edge bounds, and stays below U.

4. **Failure and ties, lines 37–45.** A failed weak cut supplies j with L_j < M_i. The perturbation leaves L_j < v_i and gives v_j < v_i. Thus x_j < x_i, including when x_i was raised by L_i. A failed strict cut needs only L_j ≤ M_i and v_j ≤ v_i = M_i. Equality correctly defeats a strict hit. If an earlier window reaches b, the failed cut at b−1 and success at b imply L_b < M_{b−1} for weak tests or L_b ≤ M_{b−1} for strict tests. Otherwise M_b = M_{b−1}, and the cut at b would already work at b−1. The site b itself therefore defeats every earlier window that reaches it. No suffix choice can erase this witness.

5. **Joining, lines 47–53.** Since L_b ≤ M_b and v_b ≤ M_b, one has L_b ≤ x_b ≤ M_b ≤ F_b ≤ L_{b+1}, with the needed strict inequality at a strict cut. Hence 0 ≤ L_{b+1} − x_b ≤ L_{b+1} − L_b ≤ u_b. This uses feasibility of L only on that edge. In the next coordinates y_i = −x_i + h_i, choosing x_{b+1} = L_{b+1} gives y_{b+1} = h_{b+1} − L_{b+1} = U^{new}_{b+1}. The two segments specify the same physical entry there. No longer edge reaches across the join. All later values in old coordinates are at least the old L because the concatenation is feasible. This proves that the earlier successes persist. There is no requirement that x_b itself equal L_b.

6. **Termination and quantifiers, lines 19–21, 35–37, 53.** A missing cut requires constructing the whole remaining chain, including the lookahead beyond H. The proof does so. An empty search after a cut at H automatically fails. A final successful stage can continue along L, and an initial positive start can use the first U up to a. A missing cut witnesses failure on one admissible profile. Others may or may not complete the pattern. The proof says nothing about earliest hits, the endpoint-only restart, or the distinction between ambiguity and impossibility.

7. **Negative controls, lines 59–62.** Both are valid. In the same-sign example L = (0,−1,0,1), U = (0,1,2,1). The first deadline is 1, yet the second cut is missing. If T₁ ≥ 0, avoiding both later hits would require T₁ > T₂ > 1. If T₁ < 0, then T₂ ≤ T₁+1 < 1 and sites 1 and 2 both hit. The no-descent example forces a weak hit at 0 even though 1 > 0 prevents the cut.

## Refinements

**An arbitrary delayed prefix can be retained.** Suppose a feasible completion of a fixed prefix through b has no hit on [a,b−1]. The rightmost minimum argument forces that minimum to occur at b. A weak test cannot have an earlier tied minimum, since that tie would qualify using the prefix and the lower bounds after b. With strict tests ties are harmless. Thus b defeats every earlier window crossing b, and each window ending before b is fixed. The prefix has x_b ≤ M_b and remains valid under the same restart at L_{b+1}. This strengthening concerns the current stage. Earlier decisions in a multistage application must already be secured by their own deadlines.

**A linear choice of δ.** Line 29 asks for a bound on every positive pairwise gap U_k − L_j. Enumerating those gaps would be quadratic. For a weak stage take δ equal to the minimum of 1, the positive d_i, and the margins M_i − F_i for the failed cuts scanned before success or exhaustion, divided by n+1. The proof uses a minimizing j of F_i in each complete constructed window. For b > a, L_b ≤ M_b ≤ F_b implies F_{b−1} = L_b, so the recorded margin at b−1 suffices for all crossing windows. The resulting calculation uses linearly many arithmetic and comparison operations at fixed widths and stage count. This is an operation count, with exact rational bit costs separate.

**Weaker edge assumptions.** The argument only needs u_i ≥ 0 throughout and d_i ≥ 0 with positive d_i for weak stages, where δ > 0 is used. The same proof works when these are the permitted intervals. These sufficient conditions need not be necessary for a given panel.

**Further negative controls.** Dropping nonnegative upward allowance wholesale fails for either tie convention. With width 1, H = 2, boxes {0}, [−1,1], [−2,0], {−1/2} and increments [−2,2], [−2,−1], [−2,2], the two endpoint vectors of the boxes are feasible. Thus M = (0,0,0) and F = (−1,−2,−1/2), with no cut. Yet x₁ > 0 gives a strict hit at 0, and x₁ ≤ 0 gives x₂ ≤ −1 < −1/2, a strict hit at 2. The naive endpoint-only replacement F_i = L_{i+4} also fails. Take the fixed sequence (0,2,0,0,−1,1), increment bounds [−3,3], and H = 1. The rule gives M₁ = 0 < 1 although neither endpoint comparison holds.

## Independent construction

A second proof builds each stage backwards. Put δ = 0 for strict tests, and use the linear positive choice above for weak tests. With a cut, set z_b = L_b and truncate earlier windows at b. Without a cut, set z_i = L_i after H and keep windows complete. At each earlier candidate i with failed cut, write W_i for this possibly truncated forward window and set

    z_i = max(L_i, z_{i+1} − u_i, min_{j in W_i} z_j + δ).

Feasibility of L, the inclusion of i+1 in W_i, and δ ≤ d_i give z_i ≤ z_{i+1}+d_i. The opposite bound and a witness of failure hold by construction. To check upper boxes put p_i = M_i − (i−a)δ, extending M along the tail. Inductively z_i ≤ max(L_i,p_i) ≤ U_i. Indeed z_{i+1} − u_i ≤ max(L_i,p_i), and some j in W_i has L_j ≤ p_i − δ by the failed margin or the crossing argument at b. Since p_j ≤ p_i − δ, the induction gives z_j ≤ p_i − δ. At a cut z_b ≤ M_b.

To ensure the required starting value define q_a = U_a and q_{i+1} = q_i − d_i. Replace z by max(z,q). The cone q is at most U by edge feasibility of U, and it decreases by at least δ on every step. Each existing witness j still satisfies max(z_j,q_j) ≤ max(z_i,q_i) − δ. Also q_b ≤ q_k ≤ U_k for a ≤ k ≤ b, so the endpoint remains at most M_b. The restart now follows by the same single-edge argument. This independent derivation supports the simpler forward proof in the submission.
