# AH1 · Review of the alternating extrema theorem

**Decision on December 30, 2026 — retain the theorem, narrow the originality claim and revise before submission.** The reviewers found no error in the registered full-window result. The main publication risk is whether the short argument that combines stages contributes enough beyond earlier work on guaranteed minima. The 24 primary examples remain illustrations on the same archived grids.

[Revised proof](alternating-extrema/proof.md) · [Illustrated PDF](alternating-extrema/AH1_proof.pdf) · [Original proof under review](https://github.com/JaredVogler2/Agent_discovery/blob/05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32/projects/AH1/alternating-extrema/proof.md) · [Registered conjecture](blocks-plan.md)

**Later follow-up.** The [comparison study](benchmark/README.md) now includes repeated graph floodings, two general solvers, a play-operator comparison and a sharper boundary theorem. The original assessment below records the review before those tests.

## Review process

Three separate AI reviewers started with the question and protocol, without the preceding conversation or the lead’s conclusion. The mathematical reviewer reconstructed an argument before reading the proof. The experimental reviewer built an exact oracle before comparing it with the original test suite, then replaced an overlapping test family. The literature reviewer searched for earlier results and compared the strongest ones with the claim. The reviewers had access to the public repository. The integrating reviewer discussed the delayed-prefix refinement and the terrain reduction with the relevant reviewers after their initial findings. All work was internal to the same model family. No external human peer review or journal submission occurred.

| Review | Finding | Action |
| --- | --- | --- |
| [Mathematics](review/math.md) | The sign reversal and the single connecting edge suffice. The original choice of the small decrement could invite an unnecessary quadratic search. | Gave an alternative backwards derivation, stated which prefixes survive, and used only failed-cut margins for the linear operation count. |
| [Adversarial search](review/stress/review.md) | Every proposed deadline vector was attainable, including failure of the next stage when predicted. Repeating the sign can leave each coordinate individually sharp and make the pair impossible. | Added a separating example to the proof and checked all attainable tuples in its model. |
| [Prior art and venues](review/novelty.md) | Terrain minima and graph flooding recover substantial parts of the one-stage result. Alternating constructions also have precedents. | Added explicit reductions and removed any suggestion that a one-stage cut, greedy alternation or envelope computation alone establishes novelty. |

## What the join actually guarantees

Fix a stage with a cut at b. If any feasible completion of the prefix through b avoids all earlier candidates for this stage, the rightmost prefix minimum must be b. An earlier tied minimum would also qualify for a weak test. A tie already defeats a strict test at the earlier site. Therefore the value at b itself defeats every earlier window that reaches it. Windows ending earlier are already fixed. The next lower endpoint can be reached from **every** such prefix and becomes the next upper endpoint after sign reversal. This only preserves previous stages whose own deadlines have already secured their decisions.

A useful control separates simultaneous attainment from separate maximization. For two same-sign tests of width two, weak then strict, a six-site example has exactly the pairs (0,1), (0,2), (0,3) and (1,2). Taking maxima would produce (1,3). Delaying the first hit to 1 forces the next hit at 2 by the step cap. [Exact outcomes](review/stress/output.txt) are reproduced by the [oracle](review/stress/check.py). This example intentionally violates alternation.

## Evidence and limits

| Check | Coverage | Outcome |
| --- | ---: | --- |
| [Original Z3 replay](alternating-extrema/results/summary.json) | 1,500 random, 3,888 factorial and 708 archive rows | Pinned summary and all 651 feasible trajectories reproduced byte for byte. All 330 archived latest P heights matched. |
| [New continuous oracle](review/stress/output.txt) | 46,656 six-site instances and 4,000 irregular chains | 236,177 attainable tuples summed across cases. Zero discrepancies for the guaranteed prefix, its maxima and joint attainment. |
| [Reset edge](review/prefix_results.json) | 82,977 cut stages from the same new cases | Every projected range of delayed cut values allowed the next lower endpoint. |
| [Precedent reduction](review/terrain_results.json) | 62,208 interval/width/tie choices and 972 fixed-profile/width choices | Zero differences between the graph and forward criteria in the specified small families. |

The new oracle branches on exact strict and weak differences over real variables. It reconstructs a rational witness for the predicted tuple per instance. Of the 50,656 cases, 21,335 had at least one hit followed by a missing stage with candidates still available. These finite checks challenge the proof. They do not establish the theorem for arbitrary length.

The lead’s [prefix check](review/prefix_check.py) reuses that oracle. It conditions on earlier failures within a single stage, leaving earlier stages unconstrained. It compares the entire resulting range of cut values against the deadline bound and legal reset step. Open bounds are enlarged to their closures for these non-strict checks. The same script tests a forced descent, an endpoint-only substitution and a case where removing the increment bounds after tightening preserves deadlines but changes pattern existence.

The [terrain comparison](review/terrain_check.py) uses all five-site interval vectors with endpoints in {0,1,2}, widths 1–4 and both tie rules. It enumerates boundary inequalities on every nonempty subset of eligible sites, using an increasing tilt in the weak case. It separately enumerates minimum plateaus on fixed profiles for strict tests. This checks our reduction of Driemel et al., not the entire flooding argument or a new sample of atmospheric observations. The counts across rows of the table should not be pooled.

## Publication assessment

A short algorithms note is plausible if a human specialist finds the multistage construction substantive. The difficult objection is that a reader familiar with imprecise terrain minima and morphological flooding may derive most of the argument directly. The [literature report](review/novelty.md) shows how far that derivation goes. No exact earlier statement of the full ordered theorem surfaced in this targeted search. Priority remains unresolved.

For a submission, lead with the same-sign separation, the reset lemma and the constructive joint witness. Compare with a general solver on larger chains, report the fixed-width assumptions, and obtain an external mathematical review of the reductions. Information Processing Letters is a possible format. An atmospheric publication would additionally require independent observations and a defensible physical uncertainty model. The archive starts with gridded profiles and does not revalidate raw data ingestion.

## Reproduce

Run from the repository root with assertions enabled. The review-only command uses the Python standard library, a POSIX shell, diff and sha256sum. The full option also needs NumPy and Z3 as described in the [study instructions](README.md). Recorded environment was CPython 3.12.16, NumPy 2.3.5 and Z3 4.13.3.0. The new random seed is 94520317. The original seed remains 68014.

```sh
sh projects/AH1/review/run.sh
sh projects/AH1/review/run.sh --with-archive
```

The second command includes the first. Both compare outputs in a temporary directory. The original ZIP is the December 30 pre-review computation bundle. The new tests are tracked separately in [review](review/). The registered plan, original data and original solver outputs are unchanged.
