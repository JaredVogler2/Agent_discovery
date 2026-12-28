# L4 • Wind direction after suppressing slow reports

[Methods draft](draft.md) · [Projection theorem](proof.md) · [Independent checks](review.md) · [Prior work and data](sources.md) · [Primary design](protocol.md) · [2023 follow-up](followup.md) · [2024 transfer](transfer.md)

In a synthetic deletion on filtered NOAA observations, the all-report prevailing sector ruled out 30 of 853 potential turns beyond 45° in 2023, missing the 5% prediction. It excluded 41 of 820 in 2024, exactly 5%. A three-bit magnitude summary of the omitted vector excluded 514 in the transfer panel. The sample contains positive reported speeds with known directions. No actual calm bearings were recovered.

## Replay

Run here using Python 3.12.14. Only the chart needs a third-party package (Matplotlib 3.10.8). No random draws. The 2023 files are here and the 2024 files have the same names in [2024](2024/).

```sh
set -e
python3 -B exhaustive.py > exhaustive.txt
python3 -B field.py
python3 -B summarize.py > summary.txt
python3 -B release.py > release.txt
(
    cd 2024
    python3 -B ../field.py
    python3 -B ../summarize.py > summary.txt
    python3 -B ../release.py > release.txt
)
python3 -B independent.py > independent.txt
python3 -B compare24.py > compare24.txt
MPLCONFIGDIR=/tmp/l4mpl python3 -B chart.py
```

- [exhaustive.py](exhaustive.py) enumerates labeled assignments for each vector of scores and weights, storing their best values per resulting count vector and comparing every case against [support.py](support.py).
- [field.py](field.py) reads [raw hourly data](inputs/raw.csv.gz) and [transfer data](2024/inputs/raw.csv.gz). Each field stamp is UTC. Degree is wind from, speed in tenths of m/s. qd and qs denote quality codes. [audit.csv](audit.csv) records successive exclusions by configuration. Its unchanged field denotes no suppressed observations.
- [days.csv.gz](days.csv.gz) contains day-level analyses. k denotes sector count, c the speed cap in tenths of m/s. Full and retained sector indices start at north and increase clockwise. Large means the winning sectors are at least 90° apart. Turn means a strict resultant shift beyond 45°. Base ignores the winner, mode knows it, oracle gets the complete hidden-sector histogram. Fixed uses the exact individual hidden speeds. Cap knows only their common bound. Y means possible, N excluded, B numerically unresolved. Value fields are signed projection margins in tenths of m/s.
- [summarize.py](summarize.py) generates [summary.csv](summary.csv) and [summary.txt](summary.txt). Mode and oracle counts refer only to exclusions among corresponding base possibilities. The text follows CSV column order and adds leave-one-airport-out percentage ranges.
- [release.py](release.py) generates [release.csv](release.csv) and [release.txt](release.txt) for the primary cutoff. The [transfer version](2024/release.txt) also calls [controls.py](controls.py). Signed denotes the transverse component and radius denotes magnitude. Pair totals are intersections. [independent.txt](independent.txt) gives the primary verification. [compare24.txt](compare24.txt) repeats that line then checks transfer summaries. [Figure](certification.png) uses the transfer table.

## Optional online reconstruction

The committed transformed data and manifests are the replay inputs. For a fresh download from the NOAA public AWS bucket, run the following with new output and cache paths. Keep the two caches separate, since the filenames identify stations. Compare station hashes before attributing any differences to code.

```sh
python3 -B retrieve.py fresh23 /tmp/l4fresh23 2023
python3 -B retrieve.py fresh24 /tmp/l4fresh24 2024
diff inputs/manifest.csv fresh23/manifest.csv
diff 2024/inputs/manifest.csv fresh24/manifest.csv
```

See [source log](sources.md) for licensing. Data have been filtered and transformed. No NOAA endorsement is implied.
