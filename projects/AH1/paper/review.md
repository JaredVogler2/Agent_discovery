# AH1 manuscript review and revision record

30 December 2026 · [Revised PDF](AH1_IPL.pdf) · [LaTeX](AH1_IPL.tex) · [Reproduction](README.md)

Three separate OpenAI Codex agents investigated proof, algorithms and prior work. Each then read the full draft. The mathematical and algorithmic reviewers rechecked the revised arguments. The lead integrated the proposed revisions, checked sources, reran the code and inspected the typeset paper. The reviewers share a model family and project evidence. These are internal checks with correlated risks. No outside referee has assessed the work.

## Mathematical review

**Could one delayed prefix defeat every continuation?** The first version blurred two questions. Every prefix reaching a cut at the required delay retains that hit under all legal extensions. A particular prefix can still lose a later optimum. The introduction now distinguishes these properties. The strict-first example on page 5 shows the loss even with an optimal first detection.

**Are the exit inequalities sufficient for every pinned starting value?** The revised proof clips a feasible path by the descending bound in equation (5). A window ending before the cut keeps its comparison partner. A window reaching the cut can use the cut itself. The proof now bounds the last decremented term explicitly and treats an immediate cut separately. Equation (6) proves that every allowed exit can reach the next floor.

**How sharp is the window assumption?** The counterexample for a drop in a right end now works with the prescribed initial site by assigning a descending prefix. It defeats this particular test under either tie rule. This gives no impossibility result for other algorithms.

## Algorithmic review

**Could a real supremum suffice?** The reviewer supplied four sites with two tie policies. The reachable next intervals are [1,2) and [1,2]. The identical supremum hides a different optimum. Section 4 includes witnesses and a failure of joint coordinate maximization. The example rules out discarding attainability from this representation. It gives no general lower bound on memory.

**Does the compressed state produce an actual trajectory?** The reviewer developed and implemented the symbolic forward construction. A coefficient tracks successive strict decreases when ties would trigger a weak hit. A sign reversal resets it. The proof counts traversed edges to justify the integer specialization, gives a separate choice for real data and explains why the floor cannot lift the value at a cut. A single bit computes report dates. The witness also uses the coefficient.

**What happens on the last candidate?** Algorithm 1 now finishes on the current floor if the horizon or the list of stages is exhausted at a hit. With no hit it instead continues the recurrence through the end, preserving the remaining comparison windows. The bounded-look-ahead estimate assumes on-demand access. The Python implementation pays the full validation and array construction costs.

## Literature and editorial review

The literature reviewer challenged a broad novelty claim and identified two more relevant methods. The revision places the following comparisons before the results.

| Earlier work | What it already provides | Remaining question for AH1 |
| --- | --- | --- |
| [Villaverde and Kreinovich](https://www.reliable-computing.org/archive/reliable-computing-journal/1993/interval-computations-1993-4-pp-176-194.pdf) | Extrema from interval measurements and monotone feasibility | How do shifted multi-site tests interact with adjacent step limits? |
| [Łochowski and Ghomrasni](https://arxiv.org/abs/1311.6405), Theorem 8 proof | Alternating switches in the strict width-one setting, up to an index shift and the first direction | What survives larger windows, changing coordinates and repeated signs? |
| [Driemel et al.](https://doi.org/10.20382/jocg.v4i1a3) and [Meyer](https://arxiv.org/abs/1305.5756) | A prefix boundary comparison and a highest flooding for the fixed-width strict stage | Which boundary values preserve the first hit and admit an optimal continuation? |
| [Allamigeon et al.](https://arxiv.org/abs/1308.2122), Theorem 11 | General projection of mixed tropical constraints, applicable to a prescribed first hit in one frame | Can the projection at the latest hit be written explicitly and passed to the next frame? |
| [Dutertre and de Moura](https://doi.org/10.1007/11817963_11), Section 5 | Symbolic infinitesimals for strict inequalities | How can this particular scan emit a single witness with a bounded coefficient? |

The targeted search included interval extrema, time-dependent play operators, imprecise terrain minima, flooding under a ceiling, tropical Fourier–Motzkin elimination and symbolic treatment of strict inequalities. See the [earlier search](../review/novelty.md) and [editorial comparison](../benchmark/editorial.md) for related routes. This was a focused literature check. Priority, including the possibility that the new formulas follow quickly from another result, remains unresolved.

## Evidence and decision

The [December 28 registration](../blocks-plan.md) concerns alternating signs. The [later boundary analysis](../benchmark/flood_theory.md) introduced the general endpoint formulas. The constructive scan for repeated signs is a further development. An exploratory pilot with other seeds was stopped before its output was reviewed. Its data do not enter the table. The [verification plan](verification-plan.md) fixed the new schedule draws before the reported run. The prior base generator and some chains were already known. No changes to the planned test or exclusions were needed. Hand examples are separate.

The exact oracle enumerated all reports on each of the 5,000 planned instances. All computed optima and witnesses passed. Only 752 optimal reports contained at least two finite hits. The test set therefore gives more coverage to short reports than long ones. The oracle shares the generator and input representation with the experiment but does not use the cut or restart formulas.

**Editorial judgment.** The exact exit interval, the restart rule and the forward witness together merit specialist review as a short algorithms paper. The strongest objection is that a specialist may view them as a direct application of existing projection or flooding methods. The [timing comparison](../benchmark/README.md) gives no evidence of a decisive advantage over specialized flooding. The draft makes no speed record, priority, weather forecasting or operational safety claim. Before any submission, a human researcher should independently check the proofs and references, assess overlap, establish contributions and responsibility, and review the journal's current requirements for AI use.
