# Y1 • Recoding margins for the San Cristobal midden

[Manuscript](draft.md) · [Protocol](protocol.md) · [Source follow-up](extension.md) · [Provenance and prior art](sources.md) · [Primary table scan](https://archive.org/download/jstor-660598/660598.pdf)

All 27 initially informative six-type quartets require at least 36 unrestricted edits to reverse their middle depth pair. Changing only Type II colors cannot reverse any. Yet withholding one historically questioned Biscuit fragment at depth 10 makes another 46 quartets informative. The conclusion depends strongly on which subsets pass the exact seriation test.

## Reproduce

Python 3.12.14 with NumPy 2.3.5, Matplotlib 3.10.8, SciPy 1.17.0, OR-Tools 9.14.6206 (pandas 2.2.3 and protobuf 6.31.1). Use a virtual environment with these packages. The full replay is offline after installation and can take several minutes. All discrete solver runs use one worker and seed 20261228. No random sampling.

```sh
set -e
python3 -B original.py
python3 -B field.py
python3 -B synthetic.py > synthetic.txt
python3 -B color.py > color.txt
python3 -B history.py > history.txt
python3 -B summarize.py > summaries.txt
python3 -B independent.py > independent.txt
python3 -B peaks.py > peaks.txt
python3 -B prefix.py > prefix.txt
XDG_CACHE_HOME=/tmp/y1cache MPLCONFIGDIR=/tmp/y1mpl python3 -B figure.py
sha256sum -c checksums.txt
```

[original.csv](original.csv) preserves three question marks and blank cells in the public-domain 1916 table. [Nelson.csv](Nelson.csv) is separately credited to the archdata export, GPL version 2 or later. [Sources and license](sources.md). The first command checks the historical transcription against the numeric export or reconstructs that export if missing. Optional network retrieval in a separate directory via `python3 -B fetch.py` should match [retrieval.txt](retrieval.txt). Preserve the frozen data when comparing future releases. Equivalent optimal edited tables and plot bytes may vary across software builds.

- [orders.py](orders.py) scores all permutations. [optimize.py](optimize.py) encodes strict valleys. In [quartets.csv](quartets.csv) depths run deepest A to shallowest D. Orders list all anchored solutions. BC means B precedes C, while CB means the reverse. Blank optima mean no forced initial direction. Columns ending lb give solver lower bounds. [witnesses.jsonl](witnesses.jsonl) provides complete edited counts ordered by depth and all resulting feasible orders. Columns follow Nelson.csv after Corrugated, with pooled replacing the three Type II columns by their sum.
- [Synthetic cases](synthetic.csv) use zero-based lexicographic order of the four rows, each a three-part weak composition of two. [color.jsonl](color.jsonl) gives a fixed-column obstruction per opposing order as zero-based earlier, middle, later row indices and type index.
- [scenarios.csv](scenarios.csv) and [classifications.csv](classifications.csv) encode the three flags as strings in the order depth 9 Biscuit, depth 10 Biscuit, depth 6 Type III. One retains and zero withholds. Six and pooled retain Biscuit. Five and three omit it. Pooled and three merge Type II. [longest.csv](longest.csv) lists every maximum order using the same deepest-before-shallowest orientation. [summaries.txt](summaries.txt) and [history.txt](history.txt) give overlap, deletion and scenario comparisons.
- [independent.py](independent.py) uses contiguous upper level sets. [peaks.py](peaks.py) uses another solver with a single rise-to-fall change per type. [prefix.py](prefix.py) independently counts feasible orders by subset and final row. The latter two import the first checker so their logs repeat its initial checks.
