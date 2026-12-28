# N2 · Minimum drift of stage at fixed discharge

[Technical note](draft.md) · [Mathematical proof](proof.md) · [Prior work, data and rights](sources.md) · [Field review](field-review.md) · [Family review](family-review.md)

Two of 19 eligible primary windows require more than 0.01 ft/day given ±5% discharge and ±0.02 ft stage. The prediction that at least one of the 19 would require faster drift under a common shift **failed**. Omaha 2010 separates the two models in the preceding-year controls. Vicksburg's largest bound drops sharply just above 5.097% discharge tolerance. No inference of physical causation or stable datum.

The [protocol](protocol.md) was registered at cdabd58. The [tolerance follow-up](tolerance.md) at 6f22206 uses the same measurements after inspecting primary results. The initial synthetic pair-spacing formula failed in 24 of 27 cases. See [corrected derivation](family-review.md). These are deterministic results with no random seeds. Patent search access failed. The scope of priority remains unresolved.

## Reproduce offline

Use the project directory and Python 3.12.14. Core runs use the standard library only. Keep assertions enabled. The final three reviewer checks use the review environment with NumPy 2.3.5 and SciPy 1.17.0. Run in a disposable checkout or copy because commands rewrite generated tables.

```sh
python3 -B pair.py
python3 -B synthetic.py > synthetic.txt
python3 -B analyze.py > results.txt
python3 -B tolerance.py > sweep.txt
python3 -B figure.py
python3 -B family_check.py
python3 -B field_review.py
python3 -B compare_visits.py
python3 -B check_witnesses.py
```

The independent field review reproduced all 7,326 pairs and primary findings. The separate exact checker verified all 733 eligible window and scenario combinations. The sweep includes internal certificate, boundary, monotonicity and main-value checks. The [field review](field-review.md) states where independent coverage ends.

## Inputs and outputs

- [field.csv.gz](field.csv.gz) and [channel.csv.gz](channel.csv.gz) are the archived USGS measurement properties plus row IDs. [sources.csv](sources.csv) identifies original response hashes, counts and URLs. Optional live retrieval in a scratch copy uses `python3 -B fetch.py ./new-cache` with an empty cache folder. This issues 24 public API requests, reuses cached JSON on rerun, compares decompressed tables with existing inputs if present and regenerates the manifest. Changing service metadata can affect response hashes even if observations match. Preserve the archived snapshot when testing revisions.
- [pair.py](pair.py) writes [audit.csv](audit.csv) with the first reason for exclusion and [observations.csv](observations.csv) with retained visits, agency IDs, UTC timestamps, discharge in ft³/s and stage in feet.
- [synthetic.py](synthetic.py) writes [family.csv](family.csv), [tiny.csv](tiny.csv) and [summary](synthetic.txt). Each two-digit box in tiny.csv gives its closed lower and upper limits.
- [analyze.py](analyze.py) uses [solver.py](solver.py). See [summary](results.txt), [windows.csv](windows.csv), [witnesses.csv](witnesses.csv) and [omit.csv](omit.csv). Windows span March–August UTC. Blank rates indicate exclusion. F, C and R are exact fractions in ft/day. Witness stages, bounds and shifts are in hundredths of a foot. Discharges remain in ft³/s. Indices begin at zero in the time-sorted scenario window. A pair i j forces discharge i at most j. An edge iqj means an order constraint directed from i to j, requiring discharge j at most i. An edge itj gives a time increment bound. Iterations lists C and R potential checks.
- [tolerance.py](tolerance.py) writes [sweep.csv](sweep.csv) for individual points and open intervals, [bands.csv](bands.csv) for the last tested fraction where F>0.01 and all C>F bands, and [diagnostics](sweep.txt). Here 1/20 means ±5%. [figure.py](figure.py) produces [Figure 1](figure.svg) from the sweep.
