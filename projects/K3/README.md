# K3 · Can a regional magnetometer array locate a one-station time shift?

[Report](draft.md) · [Methods](method.md) · [Independent checks](review.md) · [Sources](sources.md)

Under two imposed geographic gradients, removing a fitted plane raised subspace recovery from 109/576 to 333/576. None of the gradient cases passed the residual threshold. Unperturbed, the same method qualified 175 of 300 decisions, all correct but concentrated in seven blocks.

This benchmark adds known offsets to USGS minute data. A physical delay affecting every component at a station is indistinguishable from a timestamp shift with the same waveform. Decisions refer only to the injected changes relative to the published records. No observatory clock fault is alleged.

## Reproduction

[Primary plan](protocol.md) f85bc1a, development freeze 6639e88, [pair-corruption follow-up](robust.md) db32725 before held-out scoring. All perturbations are deterministic. No seed needed. Tested with Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. In a disposable copy here run with assertions enabled.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B run.py dev > dev.txt
python3 -B summary.py dev >> dev.txt
python3 -B lead.py dev > lead-dev.txt
python3 -B geometry.py > geometry.txt
python3 -B robust.py > robust.txt
python3 -B separation.py > separation.txt
python3 -B run.py test > test.txt
python3 -B summary.py test >> test.txt
python3 -B lead.py > lead-test.txt
python3 -B trim.py > trim.txt
MPLCONFIGDIR=/tmp/k3mpl python3 -B figure.py
~~~

- [Source data](raw.csv.gz) contain UTC day, station, minute 0..1439 and adjusted X,Y,Z in nT. The [manifest](sources.csv) and separate dev-prefixed versions give routes and hashes. Data source and acknowledgment in [sources.md](sources.md). To refresh independently, use `python3 -B extract.py /tmp/k3-cache` from a disposable copy. The extractor prioritizes the archived request URLs then tries other documented USGS data hosts. Availability may change. Use the supplied snapshot for exact reproduction. The separate development copy supports the independent script. Use `python3 -B extract.py /tmp/k3-cache dev` to refresh it.
- [Scores](scores.py) and [execution](run.py) write phase-prefixed files. The audit gives excluded sites by six-hour block. Lags have one column per pair, in minutes. Decisions use a signed station suffix, positive for delay, and none for no injection. The residual norm has units of minutes across the 15-vector. Summary columns are counts. Qualified correctness includes nulls. Omission rows retain all days except the named one.
- [Trimmed decisions](trim.csv) concern the S score only. In [trim.txt](trim.txt), columns give deleted pairs, decoder, perturbation, injection hits and trials, null false calls, qualified correct, qualified and total. In [robust.txt](robust.txt) example deletions use zero-based pair indices following the lag file column order.
- The independent review uses a covariance calculation and Gram determinants. Roundoff may change the last digits of printed norms and radii. Interpret rounded ties according to the protocol.
