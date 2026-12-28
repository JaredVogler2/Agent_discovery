# M2 · Ramped reserve energy

The [methods note](draft.md) gives the exact certificate and a matched pair showing the maximum hidden energy penalty. See [registered tests](protocol.md), [prior work](sources.md) and [independent checks](review.md).

Run here with Python 3.12.14, standard library only.

```sh
python3 -B inputs.py
python3 -B checks.py
python3 -B independent.py
python3 -B figure.py
sha256sum -c SHA256SUMS
```

* [inputs.py](inputs.py) regenerates [tiny.csv](tiny.csv) and [profiles.csv](profiles.csv) from the specified grids. Powers are space-separated including tick zero. Member 0 has the rapid pulse first.
* [certificate.py](certificate.py) implements `prepare(p,P,C,H,D)` and `query(profile,R)`. Use integers or fractions for exact calculations. The latter returns a minimum initial inventory or None for an infeasible request.
* [checks.py](checks.py) produces [summary.csv](summary.csv), including counts for the separate exact rectangle tests. The upper_positive column is a subset of excess. In [pairs.csv](pairs.csv), Rmax is common feasibility, peak is baseline maximum cumulative withdrawal, B is the plateau calculation and E includes ramps. The last column gives intercepts from slope zero upward.
* [independent.py](independent.py) uses the input CSVs and a separate state propagation. [figure.py](figure.py) regenerates [the illustration](example.svg).

No downloads, random draws or third-party data. All baseline and response units are synthetic. The tests describe a particular dispatch contract and do not diagnose real equipment.
