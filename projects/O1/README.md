# O1 · Minimum acceleration forced by uncertain latitude fixes

[Technical note](draft.md) · [Proof](proof.md) · [Search and data terms](sources.md) · [Independent review](control-review.md)

For scalar positions known only within closed intervals, let T be the largest minimum peak acceleration over all triples. The joint continuous minimum A obeys **T≤A≤2T**, sharply. The exact-value factor two is due to Favard. The proposed extension allows separate choices in the boxes for every triple.

In 151 runs from western North Pacific best tracks, 91 required A>0.20° per (6 h)² under the main scenario. Three exceeded T by both 0.05 and 20%, including one in the reserved block. Neither wider scenario retained any such material gap. These are conditional properties of reported latitudes. They do not measure vector acceleration or establish physical causes.

[Primary registration](protocol.md) at 727b8bc · development checkpoint ece8b0a · [separate control plan](control-plan.md) · [exploratory threshold plan](endpoints.md) at bcf0aa9. Earlier results with open decisions are retained. All 21 originally ambiguous strict-threshold comparisons across all scenarios resolved to equality, including 8 main cases.

## Replay

Use a disposable copy in this directory. Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 were used. Keep assertions enabled. The solver uses SciPy's bundled HiGHS. No stochastic sampling or random seeds. Different LP versions can select alternative valid witnesses. Exact checks determine validity.

~~~sh
python3 -B synthetic.py > synthetic.txt
python3 -B analyze.py development > development.txt
python3 -B control.py 2016 > control2016.csv
python3 -B compare.py development
python3 -B analyze.py reserved > reserved.txt
python3 -B control.py 2020 > control2020.csv
python3 -B compare.py reserved
python3 -B verify.py > verify.txt
python3 -B endpoints.py > endpoints.txt
python3 -B endpoint_check.py
python3 -B figure.py
~~~

[raw.csv.gz](raw.csv.gz) contains all selected source fields from seasons 2016–23. [source.txt](source.txt) records NOAA file and uncompressed subset hashes. To verify a source file use `python3 -B fetch.py /path/to/ibtracs.WP.list.v04r01.csv`. If the supplied path does not exist it will download the current file there. Historical revisions may cause mismatch. See [agency attribution and terms](sources.md). No other data are needed.

## Evidence guide

- [panel.py](panel.py) filters the paired reports. Each block has an audit table listing first exclusion counts by SID and selection status. Offgrid counts agency coordinates off the nominal 0.1° grid among accepted reports. Overlaps counts fixes with touching or overlapping ±0.05° boxes in the longest run. Panel rows contain selected positions in degrees north, UTC times and zero-based indices.
- [solver.py](solver.py) proposes and checks bounds. [analyze.py](analyze.py) generates [development](development.txt) and [reserved](reserved.txt) summaries, [first results](development_results.csv), [replication results](reserved_results.csv), and matching deletion tables. J is the best adjacent triple, T the best unrestricted triple, E the joint discrete maximum minimized across positions, and A the continuous optimum. All scores are in degrees per (6 h)². The fields threshold, material and continuous refer to A>1/5, both A−T>1/20 and A>1.2T, and A−E>1/20. Omit −1 means no deletion. Each trial deletion removes one constraint without changing elapsed time.
- Files ending in certs.jsonl.gz store positions x scaled by 10⁸, multipliers y of arbitrary common scale, second differences or piecewise accelerations z with their indicated scale, and m subdivisions per interval. [verify.py](verify.py) checks all 785 discrete and continuous certificates directly with standard-library integer and fraction arithmetic, including forward integration. [Endpoint recovery](endpoints.py) outputs [rational positions and controls](endpoints.jsonl.gz) in physical units. [Independent verification](endpoint_check.py) addresses those equalities separately.
- [Synthetic controls](synthetic.txt), [threshold outcomes](endpoints.txt), [certificate counts](verify.txt), [independent audit](control-review.md) and [figure](figure.svg) complete the evidence.
