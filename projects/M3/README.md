# M3 • Which line sets preserve a thermal contrast under uncertain extinction?

[Draft](manuscript.md) · [Primary registration](protocol.md) · [Post-primary plan](robustness-plan.md) · [Independent review](review.md) · [References, searches, data and terms](sources.md)

The primary practical prediction failed. Five of 35 eligible six-line H₂ panels preserved the entire known-screen distance from a simulated mixture to the nearest isotherm. The best distance was only 0.0211 against the 0.10 goal. A separately registered analysis on the same data found strong contrasts with wider wavelength coverage. The mathematical criterion applies independently of that choice of catalog or brightness threshold.

## Replay

CPython 3.12.14, Linux, [pinned packages](requirements.txt), no random sampling. From this folder use a writable path outside the repository for the upstream table. An existing file is reused. Compare [extract.txt](extract.txt) before replacing it, as band.py checks the file against this local record. The primary enumeration, both order tests, figure and independent checks can also use the included CSV files offline.

```sh
python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
table=/tmp/M3-RoueffEtAl.tab
python3 -B extract.py "$table" > /tmp/M3-extract.txt
cmp /tmp/M3-extract.txt extract.txt
python3 -B order.py > order.txt
python3 -B panels.py > panels.txt
python3 -B independent.py > independent.txt
python3 -B turns.py > turns.txt
python3 -B band.py "$table" > band.txt
python3 -B edge.py > edge.txt
python3 -B figure.py
```

A fresh directory containing the scripts with a second pinned table download reproduced every CSV, TXT output and figure byte-for-byte. Fixed-column extraction agreed with a separate whitespace read across the 4,712 rows for all nine used fields. Solver tie-breaking and rendering may vary across platforms.

* lines.csv lists candidate transitions by one-based data row ID. Ju and Jl denote upper and lower rotational levels, vu and vl the vibration levels. A_s is the total transition rate for that line in inverse seconds.
* orders.csv and turns.csv use digits for energy rank from zero, ordered by increasing wavelength. The primary comparison for four energies requires both m values. protect is the predicted universal property.
* panels.csv lists every separated six-line choice and each synthetic case, with known-screen distance and relative weakest flux. panels.txt reports case, maximum wavelength, floor, eligible count, protected count, protected count above 0.10 and best protected distance, floor achieved and IDs if any. controls.csv profiles the primary winner, six deletions and eight triples. p,tau describe the mixture screen, q,mu the single-temperature screen, and beta_times_10000 is the fitted inverse temperature scaled by 10,000 K.
* band.csv reports counts and best designs with 2 or 3 lines per level passing all criteria including D>0.10. isolation=1 screens other catalog lines above the contaminant threshold. neighbors.csv gives the nearest such line by conservative fractional separation, excluding itself. band.txt summarizes R=1000. independent.txt and edge.txt contain the lead's replication.
