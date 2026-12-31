# AH1 independent proof and computational audit

The companion PDF gives the theorem, proof, example and related work. The code was written separately from the archived solvers. No archived source code is executed. This bundle includes new output trajectories and summaries. The three original data files remain in the [pinned repository](https://github.com/JaredVogler2/Agent_discovery/tree/69539c78385170cac5349f9a1468beae8061345b/projects/AH1).

## Quick replay without dependencies

From the extracted directory, run the following command with Python 3.10 or later. Leave assertions enabled.

    python replay_csv.py

It checks the saved witnesses' step caps, P and R lapse inequalities, ordered first hits and summary counts. It does not verify the input boxes or prove universal statements. Use the full run below for that.

## Exact experiments

The recorded run used Python 3.12.16, NumPy 2.3.5 and Z3 4.13.3.0 through the shared library on Linux. A local installation of libz3 is sufficient with NumPy. Alternatively use Python 3.12 and the following packages.

    python -m pip install numpy==2.3.5 z3-solver==4.13.3.0
    python ah1_verify.py

This runs 1,500 random instances, 3,888 small factorial instances and two adverse controls. To include the full archive, obtain the frozen inputs, then run the following commands.

    python fetch_inputs.py
    python ah1_verify.py --input input --field-smt --out rerun
    python replay_csv.py rerun/witnesses.csv

The downloader needs access to the public GitHub repository. A local checkout also works. Set --input to the projects/AH1 directory containing profiles.csv, results.csv and independent.csv. The program verifies all three SHA-256 digests, including original line endings. The archived grids and comparison files were retrieved using the GitHub connector during this investigation. The helper's hash check was tested on these files. Its remote download path was not exercised in the restricted runtime.

Compare rerun/summary.json and rerun/witnesses.csv against results/. Version fields may differ. Use --skip-tiny and --random 0 for an archive-only run. Omitting --field-smt still replays constructed profiles and compares them with the archived answers. No solver timeouts or unknown answers count as passes. On a solver discrepancy the program writes failure.smt2 and raises an error.

## How to read the results

* Grid indices begin at zero. Height is 6 + index/4 km. The search ends at 56. Observations are in hundredths of a degree Celsius. Divide the integer vector by its denominator to obtain those units, or by 100 times its denominator for degrees Celsius. The construction uses a decrement of 1/(n+1) in scaled units only when avoiding a weak hit. This is a constructive rational choice, not a tolerance on comparisons.
* A row marked forced has three jointly latest hits. A row marked not_forced has a trajectory omitting at least one stage. The output does not determine whether some other trajectory completes it. Infeasible cases have no witness. The 57 infeasible rows and 651 feasible rows are profile-setting combinations. The synthetic profile contributes four feasible rows. Only the four full-window settings enter.
* In the primary field data 24/169 are forced and none has a fixed triple. Across all settings and controls the 165 forced rows match both archived latest P endpoints. The other 486 feasible rows have 9 zero-hit, 474 one-hit and 3 two-hit constructed counterprofiles. Their counts do not describe all possible scans.
* The Z3 model builds a Boolean ordered-scan recurrence over common real-valued temperatures. The two checks ask for any violation of the deadlines, then for joint exact attainment with a missing next stage when applicable. For an empty list of predicted cuts the first query is vacuous. The second is the substantive challenge. No comparisons are rounded. The adverse controls are deliberately outside the theorem. The solver rejects the greedy predictions and confirms the actual deadlines.
* The small design crosses every one of the 3^5 choices of [0,0], [0,1], [1,1] boxes with 8 strictness patterns and two window patterns (1,2,1) and (2,1,2). Signs are +,−,+, shifts zero, increments in [−1,1], H=2. This is exhaustive only for those inputs. The real variables are continuous. For random runs the full generator is in random_cases. It plants a feasible walk, so the distribution favors feasible instances by construction. The registered seed and ranges do not specify a unique generator.
* Archived comparisons start from the frozen gridded temperatures. Raw IGRA ingestion, new field sampling, earliest indices, an endpoint-only restart, empirical generalization and claims of publication priority are outside this test.
