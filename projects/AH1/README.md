# AH1 · When does every admissible temperature profile have a second tropopause?

**Status — [internal review complete](review.md), external review pending.** For the registered full-window grid rule, 24 of 169 feasible primary soundings force a P → R → P sequence. In each of those 24, every fixed triple of locations fails on at least one admissible profile. The follow-up gives a constructive proof that one profile realizes all three latest first hits. The result concerns a finite sensitivity model. It does not establish atmospheric prevalence or validate an official operational detector.

**Algorithms paper** · [Read the PDF](paper/AH1_IPL.pdf) · [LaTeX](paper/AH1_IPL.tex) · [Reproduce](paper/README.md) · [Review and revisions](paper/review.md)

The draft identifies all heights at which successive pieces can join. For arbitrary signs it constructs a trajectory maximizing detections in priority order. With alternating signs this same trajectory attains every individual maximum. The additional 5,000 generated cases check the algorithm. The draft is intended for *Information Processing Letters*. The draft lists Jared Vogler as author and is dated December 30, 2026. Priority and external review remain open.

## Registration and evidence

| Stage | Record |
| --- | --- |
| Original field study | [Protocol](protocol.md) · [Registration commit](https://github.com/JaredVogler2/Agent_discovery/commit/b8d9f2806d7f908e00fdb4eb66e2ac2dd9101a4f) · [Input manifest](manifest.csv) |
| Archived panel | [Gridded profiles](profiles.csv) · [Results](results.csv) · [Second encoding](independent.csv) · [Audit](audit.txt) |
| December 28 follow-up | [Original conjecture](blocks-plan.md) · [Registration commit](https://github.com/JaredVogler2/Agent_discovery/commit/69539c78385170cac5349f9a1468beae8061345b) |
| December 30 investigation | [Proof and counterexamples](alternating-extrema/proof.md) · [Illustrated PDF](alternating-extrema/AH1_proof.pdf) · [Original reproduction ZIP](alternating-extrema/AH1_reproduction.zip) |
| Internal review | [Decision](review.md) · [Mathematical audit](review/math.md) · [Exact stress tests](review/stress/review.md) · [Prior art and publication assessment](review/novelty.md) |
| Follow-up comparison | [Plan](benchmark/plan.md) · [Flooding and solver benchmark](benchmark/README.md) · [Boundary proof](benchmark/flood_theory.md) · [Publication assessment](benchmark/README.md#publication-assessment) |
| Mathematical manuscript | [Draft](paper/AH1_IPL.pdf) · [Verification plan](paper/verification-plan.md) · [Algorithm](paper/forward.py) · [Results](paper/forward_results.json) |
| Verification | [Code](alternating-extrema/ah1_verify.py) · [Summary](alternating-extrema/results/summary.json) · [Constructed trajectories](alternating-extrema/results/witnesses.csv) · [Checksums](alternating-extrema/SHA256SUMS) |

The follow-up reuses the frozen grids. The new trajectories are separate from the original [panel witnesses](witnesses.csv.gz). The original protocol, conjecture, data, code and audit are unchanged.

## Reproduce from this repository

From the repository root, use Python 3.12 with NumPy 2.3.5 and the Z3 shared library 4.13.3. The [reproduction guide](alternating-extrema/README.md) gives installation details. The first command after changing directories uses only the standard library. The full experiment checks the three parent CSVs against pinned SHA-256 digests and writes to a temporary directory.

```sh
cd projects/AH1/alternating-extrema
python3 replay_csv.py
out=$(mktemp -d)
python3 ah1_verify.py --input .. --field-smt --out "$out"
python3 replay_csv.py "$out/witnesses.csv"
cmp results/witnesses.csv "$out/witnesses.csv"
sha256sum -c SHA256SUMS
```

The [PDF generator](alternating-extrema/make_note.py) uses ReportLab 4.4.10, NumPy and the Debian DejaVu fonts under `/usr/share/fonts/truetype/dejavu/`. Run it in a working copy of the follow-up directory because it writes the PDF there. The generator pins the PDF timestamp to the revision date.

## Reading the evidence

| Field setting | Feasible | Forced doubles | With a universal triple |
| --- | ---: | ---: | ---: |
| Alternate levels, ±0.10 K | 169 | 24 | 0 |
| All levels, ±0.10 K | 133 | 109 | 106 |
| Every fourth level, ±0.10 K | 176 | 1 | 0 |
| Alternate levels, exact | 169 | 27 | 0 |

Four of 180 scheduled soundings lacked bracketing. The 176 remaining profiles appear under each setting. Adding four synthetic positives gives 708 rows, including 57 infeasible and 651 feasible. All 165 forced rows matched both archived latest P heights. The other 486 feasible rows have explicit trajectories missing at least one stage. Such a trajectory refutes necessity but does not decide whether the sequence is possible.

The separate real-arithmetic encoding also agreed on 1,500 seeded random cases and 3,888 small factorial cases. Two out-of-scope controls failed as intended. These are internal AI-generated analyses requested by Jared Vogler. Priority and external review remain open. Three reviewers found no in-scope counterexample. The new [test suite](review/run.sh) covers 50,656 chains. Earlier work on terrain minima and flooding substantially narrows the candidate advance to the joint construction. See the [review and reproduction commands](review.md#reproduce).

## What the benchmark adds

The [flooding comparison](benchmark/flooding.md) shows why two valid floods can give an invalid join. This happened in 5 of the 24 forced primary cases when the boundary condition was omitted. The [40-case benchmark](benchmark/README.md) found similar times for AH1 and a path-specific flooding scan. Both Z3 modes and the revised HiGHS model agreed with the latest dates. The [first integer run](benchmark/solvers.md) had 108 suboptimal results and was excluded from solver timing comparisons. The best case for a short paper is the [boundary projection and sharp window condition](benchmark/flood_theory.md). These extensions are exploratory.

[Research index](../../README.md) · [Live queue](../../queue.csv) · [Research log](../../LOG.md)
