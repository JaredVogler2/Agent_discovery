# Z3 · Bounds from sound level summaries

[Methods note and figure](draft.md) · [Data attribution and related work](sources.md) · [Independent review](review.md)

Under an explicit rank convention and background cap, 196 five-minute records forced a residual majority. An elementary high-L10 condition explains 193. The observed-bin check showed low sensitivity. No source was identified. Three archives were unreadable, 13 nominal triplets incompatible, and no complete calendar days qualified.

## Replay

From this folder run `sh replay.sh`. It creates a temporary build directory, compiles the C++17 solver, reruns the analyses, checks, figure and SHA-256 comparison, and removes the temporary build. No random draws. Tested with Debian GCC 14.2.0 including libquadmath, Python 3.12.14, pandas 2.2.3, NumPy 2.3.5 and Matplotlib 3.10.8. Byte comparisons of compressed files, floating output and graphics can depend on toolchain, architecture, fonts and package versions.

The included [snapshot](levels.csv.gz) avoids network dependency. To check retrieval separately in an empty directory run `python3 -B /absolute/path/to/fetch.py` with curl installed. Compare levels.csv.gz and sources.csv against [checksums](SHA256SUMS) before replacing any snapshot. Resources may change. Dublin City Council, [Ambient Sound Monitoring Network](https://data.smartdublin.ie/dataset/ambient-sound-monitoring-network), Creative Commons Attribution. Selection and transformations are documented in [sources.md](sources.md).

## Execution order

1. [Main plan](protocol.md), registration 95d4693. [Interior-window amendment](day-plan.md), registration 1eb505d after finding zero complete days. The initial [review plan](audit-plan.md) precedes the reviewer's count. See [review](review.md) for the post-result complementary check.
2. `g++ -O3 -std=c++17 solve.cpp -o "$temp/solver"` then `python3 -B analyze.py "$temp/solver" > results.txt`, with temp as in replay.sh.
3. `python3 -B tests.py "$temp/solver" > tests.txt` checks nine boundary examples including ties and contradictions, then repeats all incompatible and near-half cases (within 0.0001), plus the examples, in GCC binary128. This changes scale tolerance from 10⁻¹⁵ to 10⁻²⁸. All 125 comparisons matched feasible counts and objectives to 10⁻¹¹. Two window means close to threshold or rounding boundaries were rechecked with 50-digit Decimal. These numerical checks do not constitute exact interval arithmetic.
4. `python3 -B independent.py > independent.txt`, `python3 -B top.py > top.txt`, `python3 -B observed.py > observed.txt` replay the independent witnesses and known-bin checks.
5. `python3 -B figure.py > diagnostics.txt` writes the figure and evaluates incompatible lower sums, mean widths and both majority mechanisms.

## Formats

* [Source counts](sources.csv) count every duplicate key once in duplicate and every subsequent occurrence in extra_copy. The compressed levels use local YYYYMMDDhhmm stamps and hundredths of dB for Leq, L10 and L95. [Sample](sample.csv) retains the four fixed times. [Windows](days.csv) use YYYYMMDD, unrounded synthetic mean level in hundredths of dB, order statistics in hundredths, count above threshold, observed share and share minus count/286.
* [Period results](within.csv.gz) and [window results](daily.csv.gz) are indexed by site, stamp and model in the order described in the note. first, last and number summarize feasible counts. inf and sup bound high energy. c05, c1 and c15 give lower residual shares. m1 and z1 identify a minimizing count and possibly limiting scale at β = 1. Blank fields mark infeasibility. [Period counts](within_counts.csv) and [window counts](daily_counts.csv) summarize by site. Reference truth columns only apply to observed-bin windows.
* The solver reads whitespace-separated rows with bin count, printed Leq, rounding half-width, lower and upper support, number of ranks and pairs of rank and printed level. All levels and rounding widths here are integer thousandths of dB. Output follows the numeric result columns above with first = −1 for incompatible inputs.
