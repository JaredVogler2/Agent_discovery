# AH1 · What does the multistage construction add?

30 December 2026 in New York · 31 December UTC · [Study](../README.md) · [Registered conjecture](../blocks-plan.md) · [Reviewed theorem](../alternating-extrema/proof.md) · [Comparison plan committed before timing](https://github.com/JaredVogler2/Agent_discovery/commit/7ea940a65325792db4e5f936a1c51186dd73314a)

**Verdict.** Ordinary graph flooding supplies a one-stage deadline and a feasible profile. AH1 proves which boundary value lets the next flood start without losing that deadline. Under sign reversal, one trajectory attains every stage's individually latest first hit and avoids the first stage that can be missed. The stronger case for a short paper combines this result with an exact description of the possible boundary values and a sharp condition for irregular windows. Priority remains open.

## What survives comparison with prior work?

| Step | What is already available | What we still have to show |
| --- | --- | --- |
| One stage | [Driemel et al.](https://arxiv.org/pdf/1111.1651#page=21) give a criterion for guaranteed minima. [Meyer](https://arxiv.org/pdf/1305.5756) gives the highest flooding below a ceiling. | Interpret the first forward hit on the suffix graph, transfer adjacent bounds from the tight floor and handle weak ties by a small tilt. These are short deductions. |
| Strict width one on one series and its negative | The [play operator paper](https://doi.org/10.1002/mma.3077) already has the corresponding up/down switches. Our translation identifies the switch index with the deadline plus one. | Ordinary projection fails at width two. Lowering a temporary floor and lifting the result still recovers one strict stage. See the [explicit reductions](editorial.md). |
| Several widths, offsets and tie rules | Once the new start is prescribed, even an ordinary conditioned flood suffices at each stage. | Prove that **every prefix delayed to its deadline** can be retained, all earlier comparisons remain decided and the next optimum is still attainable. [Two implementations and proof](flooding.md). |
| Failure of alternation | Two marginal optima can be mutually incompatible. | An exact projection gives the lexicographically latest dates for arbitrary signs. This conditional objective can differ from the forced prefix. [Derivation and counterexample](flood_theory.md). |

**Why the boundary matters.** For two unit-width strict stages, simply joining optimal floods can give $(0,0,2,2,1)$ under unit step limits. Choosing the next reachable endpoint gives $(0,0,1,2,1)$ with the same latest hits 1 and 3. Across 651 feasible archived settings, raw concatenation broke a step bound in 173, including **5 of the original 24 forced primary doubles**. All three boundary-aware implementations passed exact replay on the 651 settings and 5,388 additional reused cases. The [per-profile violations](graph_results.json) include a real example with a 3.55 degree step under a 3.50 degree limit. This experiment isolates the cost of omitting the boundary condition. It does not imply that general flooding fails when supplied with that condition.

## Exploratory results beyond the timing plan

- **Sharp window condition.** For a fixed schedule of nonempty complete windows $[i+1,e_i]$, the single-stage cut works for every admissible input and start exactly when the right endpoints are nondecreasing. A backward jump always permits a singleton-box counterexample for either tie rule. Nondecreasing schedules preserve the alternating theorem. This includes irregular grids when a common physical look-ahead yields such windows.
- **State between stages.** For arbitrary signs, if earlier dates are fixed at their latest attainable values, the next date needs only the supremum of possible starts and a bit saying whether it is attainable. A reversal restores the full upper endpoint. The [proof](flood_theory.md) also gives the entire interval for reconstructing witnesses.
- **Checks.** [Window and endpoint tests](boundary_results.json) include every six-site window schedule, 7,874 start pins against real difference constraints and 58,000 strict projection tests. Both the full and compressed date scans agreed with [exact enumeration](lex_results.json) on 2,500 seeded cases. In 34 the unconditional greedy scan gave different dates. In eight a shorter report was attainable, showing why lexicographic delay cannot decide forcedness. The oracle supplies replay witnesses in that test. These analyses reuse previous generators and include post-plan deductions.

## Benchmark on 40 matched cases

We used the [planned](plan.md) 24 synthetic cases and 16 archived primary grids. Twelve synthetic and three field cases forced the entire sequence. The remaining 25 allowed a missing stage. Synthetic lengths range from 32 to 512, widths from 1 to 16 and stage counts from 1 to 8. Each synthetic cell has one full and one omitted-turn variant. The field cases are every eleventh eligible grid in file order, starting at zero. There are no infeasible inputs in this timing panel.

Each time is the median of 40 per-case medians in milliseconds. **Relative time** is the median of the 40 ratios to the greedy method in the same campaign. It can differ from the ratio of the time columns. For repeat spread, divide the slowest repeat by the fastest on each case and take the median of those ratios. A ratio near one is a practical tie here.

| Campaign and method | All ms | Synthetic ms | Field ms | Relative time | Repeat spread |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial · AH1 reference | 0.286 | 0.415 | 0.194 | 1.00× | 1.28× |
| Initial · heap flooding with reset | 0.632 | 1.234 | 0.493 | 2.60× | 1.37× |
| Initial · path marker flooding with reset | 0.269 | 0.408 | 0.190 | 0.96× | 1.37× |
| Supplementary · AH1 reference | 0.297 | 0.402 | 0.198 | 1.00× | 1.95× |
| Supplementary · heap flooding with reset | 0.683 | 1.174 | 0.455 | 2.56× | 1.56× |
| Supplementary · path marker flooding with reset | 0.311 | 0.411 | 0.172 | 0.99× | 1.61× |
| Supplementary · HiGHS mixed-integer optimization | 60.552 | 99.196 | 37.821 | 207× | 1.60× |
| SMT · AH1 reference | 0.269 | 0.377 | 0.203 | 1.00× | 1.76× |
| SMT · Z3 linear real arithmetic | 114.244 | 236.455 | 94.426 | 488× | 1.52× |
| SMT · Z3 real difference logic | 98.158 | 206.072 | 86.540 | 444× | 1.48× |

**Correctness and exclusions.** The two Z3 configurations each matched all 40 vectors on all three repeats, including joint model extraction. The supplementary HiGHS run also matched all 120. All saved profiles were replayed exactly. There were no timeouts. The first all-integer HiGHS run reported zero gap on **108 suboptimal answers in 36 cases**. Feasible assignments with lower cost passed exact checks against the original matrices. We excluded that entire solver series from timing comparisons. The [solver report](solvers.md) includes the changes to the formulation and presolve, a six-site reproduction and the unresolved cause. The [initial data](results/initial/compare_runs.csv) remain available alongside the [supplementary](results/compare_runs.csv) and [SMT](results/smt_runs.csv) runs.

**Interpretation.** The marker scan was faster than the reference in 30 of 40 initial cases and 22 of 40 supplementary cases. Its paired medians are within 5% of parity, inside the observed variability. The heap includes generic graph propagation. The marker code uses the cut condition directly, a sliding minimum and a backwards pass. The reference directly scans each window and also checks slope assumptions, which the graph implementations take as given. These Python implementations show little reason to choose between the specialized scans on speed. Both avoid repeated general-purpose optimization. The SMT modes belong to a single engine. They independently search unrestricted deadlines and then test joint attainment. HiGHS optimizes one aggregate objective. This difference in work matters when interpreting the numbers.

**Measurement limits.** Wall time covers model or array construction through witness extraction. It excludes imports, panel generation, independent replay and cold-start initialization. We warmed each method, rotated order and recorded three rounds. The graph campaigns batch 11 calls per structural method and divide elapsed time by 11. HiGHS and each SMT campaign method run once per row. Z3 reuses one reset context per mode, with a 5 s query and 15 s total budget per case. HiGHS uses one solver thread and a 5 s solver limit. Tests used a shared Linux environment on an AMD EPYC 9V74 with Python 3.12.16. The campaigns ran separately with possible resource contention. These are descriptive results on related instances. No scaling law, statistical speed guarantee or optimal implementation follows. See [case medians](results/summary.csv), [aggregate data](results/summary.json), [initial environment](results/initial/compare_meta.json), [supplementary environment](results/compare_meta.json) and [SMT environment](results/smt_meta.json).

## Publication assessment

**Develop a short algorithms note and seek specialist review before journal submission.** The single-stage rule and the speed comparison alone would make a weak standalone paper. The most defensible focus is the exact exit interval, the collapse to one endpoint for dates, the alternating componentwise corollary and the boundary for irregular windows. Give the width-two, unanchored and same-sign counterexamples equal prominence. The strongest objection is that conditioning a series of known floods may be a short corollary once the right invariant is stated.

Three AI subagents independently examined flooding, built and ran a real-arithmetic benchmark, and reviewed originality and publication potential. The lead implemented the other comparisons, consolidated the proofs and tested the additional deductions. The [initial editorial assessment](editorial.md) recommended revision. After checking the irregular-window argument and the exit projection, the editorial reviewer supported a concise submission addressing those points. The solver reviewer separately reproduced the numerical discrepancy through the low-level interface. All reviews used the same model family. There has been no external peer review or submission.

The targeted search found strong related results in graph morphology, imprecise terrain, moving-boundary projection, temporal constraints and noisy extrema. It cannot establish priority. A venue such as [Information Processing Letters](https://shop.elsevier.com/journals/information-processing-letters/0020-0190) is plausible if the sharpened result survives a specialist comparison. If an equivalent projection or composition is already available, the remaining algorithm is better presented as a methods appendix. The field grids illustrate the construction. They provide no new atmospheric sample or validation of the uncertainty model.

## Reproduce

Use the repository checkout with the original CSV line endings. From the repository root, leave assertions enabled. The saved-data checks need NumPy and SciPy. Fresh SMT solves also need the Z3 shared library, available through the Python wheel. The low-level HiGHS diagnostic uses private interfaces of the recorded SciPy build.

```sh
cd projects/AH1/benchmark
python3 -m pip install numpy==2.3.5 scipy==1.17.0 z3-solver==4.13.3.0
sh check.sh
```

The [check script](check.sh) verifies checksums, rebuilds integer feasibility certificates, replays 1,320 stored rows and regenerates the summaries, join tests, window tests and lexicographic checks in a temporary directory. It leaves the recorded SMT searches untouched. The exact interval and window tests also run alone with Python's standard library.

For fresh timings and the numerical diagnostics, use a new output directory. Runtimes and solver outcomes can change across builds. Inspect every discrepancy. The [summarizer](summarize.py) expects complete validated blocks and rejects unexpected mismatches.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
out=$(mktemp -d)
python3 -B compare.py "$out/initial" --original > "$out/initial.log"
python3 -B compare.py "$out"
python3 -B smt_bench.py --out "$out"
python3 -B certify.py "$out/initial/compare_runs.csv" > "$out/certificates.csv"
python3 -B summarize.py "$out"
python3 -B presolve_check.py
python3 -B highs_direct.py
```

The [comparison plan](plan.md), [data checksums](SHA256SUMS) and [original review](../review.md) distinguish the registered questions, the first run and the follow-up diagnostics.
