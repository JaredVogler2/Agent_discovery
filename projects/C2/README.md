# C2 · How much waiting can a rounded service frequency hide?

[Technical note](draft.md) · [Core proofs](proof.md) · [Sparse-line proof](sparse.md) · [Independent review](review.md) · [Prior work and access gaps](sources.md)

A two-line timetable has its greatest uniform-arrival mean wait at full alignment. **With three lines the conclusion can reverse.** For 2, 3 and 5 evenly spaced trips per hour, the mean reaches 4 min 44 s, versus 4 min 20 s at full alignment. Separately, three rounded five-minute headways and 36 combined trips can hide a 535/429-minute difference between the two compatible worst-case waits. These are exact synthetic results. The research does not establish passenger experience or priority over earlier literature on periodic superposition.

The [primary registration](protocol.md) at 14dfc8f predicted alignment for pairs and triples. The triple prediction failed. The [two-trip and connectedness plan](extension.md) at 4658eb7 and the [sparse-line plan](sparse-plan.md) followed the primary results.

## Offline reproduction

Use a disposable checkout in this directory. Tested with GNU g++ 14.2.0, C++17 and Python 3.12.14 standard library. Keep assertions on. Inputs are the exhaustive multisets defined in the protocols. There are no external datasets, stochastic seeds or third-party source files.

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -Werror phase.cpp -o /tmp/c2-main
/tmp/c2-main > phases.csv
python3 -B analyze.py > results.txt
python3 -B extension.py > extension.txt
python3 -B figure.py
g++ -std=c++17 -O3 orbit.cpp -o /tmp/c2lead
/tmp/c2lead > orbit.txt
python3 -B orbit_summary.py > orbit_summary.txt
g++ -std=c++17 -O3 sparse.cpp -o /tmp/c2-sparse
/tmp/c2-sparse > sparse.txt
~~~

- [phase.cpp](phase.cpp) generates [phases.csv](phases.csv). Counts are trips per repeating hour. Periods and phase vectors use the indicated ticks per hour. States and ntied count labeled rotation classes and those attaining the maximum. Aligned and worst are squared tick-gap sums. Multiply by 30/ticks² to obtain minutes.
- [analyze.py](analyze.py) produces [waits.csv](waits.csv), [reports.csv](reports.csv), [grid.csv](grid.csv) and [results.txt](results.txt). Waits, excess over even combined spacing, gain over alignment and report widths are in minutes. The rounded vector is listed in descending order. Low and high are extrema over compatible exact counts, each already maximized over phases. The vertical bar separates tied count vectors. Grid scale 2 means each tick is subdivided into halves. Labeled schedules there include all rotations.
- [extension.py](extension.py) produces [extension.csv](extension.csv) and [extension.txt](extension.txt). The family columns are blank outside (2k,bk,ck). Scale is k. Baseline uses the last two lines alone at alignment. The gain is in minutes and all energies in squared ticks. [figure.py](figure.py) uses the primary maximizing witness for [Figure 1](figure.svg).
- [Independent review](review.md) explains the alternate checker and corrected development error. [Sparse proof](sparse.md) documents the second extension and its check. See [sources](sources.md) for links to adjacent work. No spending, filing or submission occurred.
