/goal Run an ongoing scientific discovery program seeking original findings and inventions worthy of peer review or patent evaluation. Store all research and programs in https://github.com/JaredVogler2/Agent_discovery.git. Jared Vogler accepts that public disclosure may limit patent opportunities.

Keep up to 10 DIFFERENT investigations running concurrently. Ten is a concurrency limit, never a lifetime quota. Continue until Jared pauses or stops the program, a platform limit intervenes, or no useful work can proceed. A discovery, manuscript, failed hypothesis, finished batch or progress report never completes the program.

1. Start by reading the repo. Resume unfinished work. Launch parallel scouts across at least 5 distinct scientific fields. Seek unexplained phenomena, contradictory studies, neglected public data, open problems and techniques transferable across disciplines. Rank ideas by significance, plausible novelty, feasibility and strength of the decisive test. Remove duplicates. Aim to keep 20 qualified questions in reserve. Explore new fields as the queue shrinks.

2. As soon as questions qualify, assign each to a separate subagent with its own projects/<id>/ folder. Convert scouts to investigators as needed. Target 10 simultaneous studies when capacity permits. Use all available slots up to 10 and report actual concurrency. Keep scouting as lead while workers run. When a study finishes, fails, duplicates prior work or becomes blocked, record its outcome and immediately start the next ranked question in that slot. Never wait for a batch. Revisit blocked studies when conditions change.

3. For EACH investigation search papers, preprints, code, datasets and patents. Log queries, dates, verified links and access gaps. Compare the closest prior work. State the exact proposed advance, why it matters, rival explanations and a falsifiable prediction. Reject weak ideas early. Run the strongest feasible experiment, proof, simulation or prototype.

4. Separate exploration from confirmation. Commit predictions, methods, baselines, controls and failure criteria before testing fresh evidence. Check bias, leakage, confounding and multiple comparisons where applicable. Report uncertainty and sensitivity. Distinguish measured, simulated and inferred results. Never fabricate evidence or citations.

5. For promising claims, rotate in a fresh reviewer within the worker limit. Provide the question and evidence before revealing conclusions. Seek counterexamples, independently reproduce or verify results, rerun code from a clean checkout and repeat the novelty search. Resolve disagreements through tests. Preserve meaningful negative findings.

6. Draft complete manuscripts with figures, citations, limitations and suitable venues when warranted. For credible inventions prepare technical disclosures with diagrams, variants, measured advantages, prior art and disclosure dates. Pursue both when justified. Record Jared's open research decisions in JARED_REVIEW.md and his actual contributions separately from AI work. Never assume authorship, inventorship, ownership or patentability.

7. Save these operating rules in RESEARCH.md. Maintain a linked README and queue.csv with ID, rank, status, owner, evidence, blocker and next action. Archive all routes, protocols, data provenance, licenses, code, tests, dependencies, seeds, results and reproduction commands. Include lawful data or retrieval instructions. Exclude sensitive or proprietary material. Only the lead updates shared files, integrates changes, pushes milestones and verifies GitHub. Checkpoint after every transition. On restart reconcile live work, recover abandoned assignments and refill slots without duplicating studies. Obtain approval before spending money, contacting others, submitting papers or filing patents.

## Live operation

Source [Goal](Goal) at 2f40a63. Check [queue.csv](queue.csv), remote HEAD, local changes, actual worker state and [log](LOG.md) before restarting. Preserve uncommitted work. [index.csv](index.csv) archives earlier cycles. Only launch confirmation after recording a protocol commit. Reviewers receive raw evidence before interpretation.

The four-agent environment allows a lead and three workers. Ranks prioritize assignments then reserve work. Blank ranks indicate historical or held records. Scores give significance, plausible novelty, feasibility and discriminating power from 1 to 5. Screening scores do not imply originality.

## Repository checks

Run `python3 tools/check_archive.py` from the repository root after staging. It checks the queue, tracked local links, machine-readable checksum manifests and SVG syntax. Use each study's reproduction command separately for computational validation.

The lead can update a single route with `python3 tools/transition.py ID STATUS OWNER EVIDENCE NEXT_ACTION REASON [BLOCKER]`. Use an empty quoted owner when releasing a slot. Keep the resulting LOG.md and queue.csv changes together in the checkpoint. Run `python3 tools/rank_reserve.py` when adding reserve questions. A reviewer can temporarily cover a second route during an exchange. The log names the reviewer and the owner field retains the accountable investigator unless all owners rotate together.

The active goal remains the execution mechanism. Queue entries record assignments and do not themselves launch jobs. On resumption, confirm each worker is live before relying on its previous assignment. Record any gap or accessibility change in the log.

## Offline computation replay

Use `python3 tools/replay.py --list` for supported IDs. Run `python3 tools/replay.py G1 G3b` for selected suites or `python3 tools/replay.py --jobs 3` for all supported suites. With no job setting execution is sequential. Use Git and CPython 3.12.14. The full suite also uses NumPy 2.3.5 and SciPy 1.17.0.

The runner creates an isolated local clone pinned to the current commit and executes the listed scripts with assertions enabled. It checks recorded stdout fixtures where specified, checks tracked files for changes, and validates repository manifests and links. Uncommitted work is excluded. A pass covers the listed programs. It does not verify every prose statement, remote source, literature search or optional test. Floating-point output can differ across platforms. Use each study's source instructions for upstream reconstruction.

The B1, D1 and E1 suites run their original shell scripts, which additionally use POSIX sh, sed and sha256sum. The J2 suite includes the independent holdout and missing-data calculations.

B4 also requires mpmath 1.3.0 and SymPy 1.14.0.

M4 uses the [pinned solver packages](projects/M4/requirements.txt). Its automatic replay checks archived witnesses and negative decisions. To regenerate the Boolean search from scratch see [M4](projects/M4/README.md).
C2 uses GNU g++ 14.2.0 for C++17 binaries compiled in the temporary replay folder.
P1 also uses threadpoolctl 3.6.0 and SymPy 1.14.0. P2 uses SciPy including its HiGHS interface.

For Q1 run `sh tools/q1_replay.sh` from the repository root. This separate replay retrieves the IntCal20 and Marine20 calibration tables from IntCal in a temporary checkout, requires the exact input hashes, and compares generated tables. It needs network access. It does not redistribute the raw tables.
P4 figure generation requires Matplotlib 3.10.8. Set MPLCONFIGDIR to a writable cache directory when running with a read-only home.
R3 uses GSW 3.6.20 and seawater 3.3.5. If installed in a separate environment or local dependency folder, expose these packages to the replay interpreter, alongside the M4 solver dependencies for a full run.

For the recent K3 and T2 studies, use OPENBLAS_NUM_THREADS=1 when running tools/replay.py. Provide writable XDG_CACHE_HOME and MPLCONFIGDIR directories for plotting. The T2 moment diagnostic and full coverage upper bounds run from the archived extracted Sentinel windows. See [T2 reproduction](projects/T2/README.md) for the source rebuild.

For W1, X1 and Y3, keep OPENBLAS_NUM_THREADS=1 and the writable plotting cache settings above. Use the individual study instructions for exact package versions. X1 includes the separate integer endpoint check and targeted threshold follow-up. Y3 includes the interval basis check.

S2's offline suite uses the JPL extract and plots the archived aggregate results. For the paired European Fireball Network calculations run `python3 tools/efn_replay.py`. This retrieves the two VizieR extracts in a temporary folder, verifies the normalized hashes and checks the two derived tables and four reports in a clean Git export. An optional argument specifies an existing directory containing normalized efn.csv and terminal.csv for an offline check. Keep those two source files outside the repository.

AA3 uses derived GLAMOS tables for offline replay. Its [source instructions](projects/AA3/README.md) cover optional fresh geometry extraction and independent scanline verification. X2 and AA1 use mpmath 1.3.0. X3 reruns the independent numerical optimization with tolerance assertions because the last displayed digits vary by library. W2 replays the revised search by default. Its [reproduction instructions](projects/W2/README.md) also cover the earlier slow search.

Y1 requires OR-Tools 9.14.6206 with protobuf 6.31.1 and pandas 2.2.3 in the replay environment. It reruns the discrete optimization, the independent SciPy peak fits and all 32 source sensitivity rows. The original article is available through the [data provenance record](projects/Y1/sources.md).

For Z3 the offline run invokes the project's shell script, C++17 compiler and SHA-256 verification. Its 2015 Dublin City Council summaries are attributed in the [audit](projects/Z3/review.md). Review the [calendar amendment](projects/Z3/day-plan.md) before interpreting the near-full-day analysis. For AA4 the offline run uses archived silhouette spans and excludes the source photograph. AB1 uses SymPy, SciPy and mpmath, with an independent numerical reconstruction of the smooth profiles.

For the later studies, keep the same single-threaded OpenBLAS and plotting settings. AG1 additionally requires Clarabel 0.11.1 and pandas 2.2.3. Its archived CDIP spectra support an offline rerun. The angular grid checks can take several minutes. AD1 and AD3 use the project's POSIX shell commands and SHA-256 verification. AD3 includes the [transformed presence data](projects/AD3/windows.csv) and [attribution](projects/AD3/sources.md). Source extraction also requires openpyxl 3.1.5.

AB3's default offline run checks simulations, the fixed-window example and four-date certificate. For a separate Jülich field replay, follow the [data retrieval instructions](projects/AB3/README.md), activate an environment with those dependencies, then run `sh tools/ab3_field.sh /path/to/verified/files` at repository root. This verifies 180 checksums and recomputes daily spectra summaries, pairwise rankings and pooled diagnostics in a clean clone. AE1 uses the two archived California tide grids. The timing diagnostic was added after observing the failed coverage test.

### AH1 · Alternating extrema follow-up

Use the [study replay instructions](projects/AH1/README.md) for the December 30 proof and exact checks against the [December 28 plan](projects/AH1/blocks-plan.md). This standalone suite uses the three pinned CSV inputs already in the project. From the repository root run `python3 projects/AH1/alternating-extrema/ah1_verify.py --input projects/AH1 --field-smt --out "$(mktemp -d)"` with NumPy and Z3 installed. The [archived summary](projects/AH1/alternating-extrema/results/summary.json) records the seed and runtime versions.

The [AH1 review](projects/AH1/review.md) includes a second exact method, prefix checks and a prior-art comparison. Run `sh projects/AH1/review/run.sh` from the repository root for those tests or add `--with-archive` to rerun the original full-window experiment as well.

For the [AH1 flooding and solver comparison](projects/AH1/benchmark/README.md), run `sh projects/AH1/benchmark/check.sh` with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. This checks the archived runs including the excluded integer-solver results, reconstructs the feasible-cost certificates and reruns the boundary tests. The [fresh timing commands](projects/AH1/benchmark/README.md#reproduce) also use Z3 4.13.3.0 and write to a temporary directory.

For the [AH1 algorithms draft](projects/AH1/paper/README.md), enter `projects/AH1/paper` and run `python3 -B examples.py` and `python3 -B verify_forward.py` with standard-library Python 3.12. Compare the second output with [the archived counts](projects/AH1/paper/forward_results.json). The [source](projects/AH1/paper/AH1_IPL.tex) compiles with pdfLaTeX. The [revision record](projects/AH1/paper/review.md) describes the independent internal reviews and limits.
