# R3 • Can one residual conductivity delay remove apparent density inversions?

[Protocol](protocol.md) · [Independent implementation](review.md) · [Data credits, precise URLs and prior work](sources.md)

**Rejected prediction.** The two registered spring cruises each had zero qualifying casts in which individually adjustable inversions required incompatible delays. A third cruise also had none. Only one of 26 eligible casts had even two individually removable primary inversions, so the comparison had little opportunity to reveal a conflict. Two later casts illustrate a different limitation. A correction that removes a baseline inversion can create another one elsewhere.

This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.

## Evidence and decision

We used converted, unaveraged Sea-Bird SBE 9 scans from three OOI Coastal Endurance ship cruises. The headers report a 0.073 s advance for each conductivity channel. All 38 files had contiguous scans at a nominal 24 Hz. Maximum accumulated deviation from elapsed minutes was 0.003 s. Of these, 11 did not reach 40 dbar under the validity screen and one had no usable scans. Eligibility required sufficient valid consecutive pressure levels. There were nine, nine and eight eligible casts. Every claim concerns an **additional residual shift** applied to reconstructed conductivity. The experiment does not recover raw timing.

The [plan](protocol.md) was frozen at 3cb892e before examining scan rows. The lead independently calculated the primary counts and communicated the first negative result before the investigator executed the first scoring script. The Endurance-18 results were then locked at 9b349d9 before scoring 20 and 21. The [independent check](review.md) agrees on all primary counts using the same raw windows and GSW library.

For each retained integer pressure j, we averaged seven scans of TEOS-10 potential density anomaly at zero reference pressure. We compared j with j+1 dbar on descent. A flag requires shallower minus deeper density greater than 0.010 kg/m³. Holding temperature and pressure fixed, we paired each scan with conductivity from up to four scans earlier or later, equivalent to ±1/6 s. Positive means later. Conductivity is reconstructed from reported practical salinity, temperature and pressure using GSW, then salinity and potential density are recalculated. Zero-shift salinity round-trip error was below 10⁻⁸. This is a sensitivity calculation on converted, rounded observations.

For each edge, linearly interpolate density contrast between integer shifts. Solve the threshold inequality on each segment and merge touching intervals. A local adjustment can remove any baseline flag with a nonempty admissible set. A common cast adjustment can remove at most the maximum number of these sets covering the same point. The endpoint sweep counts arrivals before departures at ties since equality clears a flag. The maximum is attained at a left endpoint whenever any set is nonempty. A second sweep over **all** edges finds the minimum total flags after allowing new ones to appear. Optimize separately in each cast before summing.

| Cruise | Edges | Initial flags I | Locally removable L | Jointly removable G | Fewest flags left over all edges |
|---|---:|---:|---:|---:|---:|
| [18, March 2023](summary18.csv) | 1,274 | 6 | 3 | 3 | 3 |
| [20, March–April 2024](summary20.csv) | 1,247 | 14 | 2 | 2 | 13 |
| [21, October 2024](summary21.csv) | 1,078 | 9 | 4 | 4 | 6 |
| Total | 3,599 | 29 | 9 | 9 | 22 |

The test required at least one cast with L>G on **each** of 18 and 20. Omitting any one cast leaves no such primary example. Only 18-001 had L≥2. Of the 29 primary flags, 20 could not be removed even locally with this shift budget. These are adjacent comparisons in correlated profiles. They cannot estimate independent event rates or establish overturning.

### When a correction moves the problem

The intervals below come from the registered all-edge check, expressed in scans with endpoints rounded for display. An edge ID j compares j and j+1 dbar. Every shift clearing the first listed edge violates the second.

| Cast | Baseline flag and shifts clearing it | Initially unflagged edge and shifts keeping it clear |
|---|---|---|
| [20-008](edges20.csv) | 99, [2.86305, 4] | 88, [−4, 0.23695] |
| [21-011](edges21.csv) | 30, [0.69213, 3.34964] | 95, [−4, 0.57438] |

For 20-008 the two other baseline flags at 94 and 163 remain under all shifts. Thus the minimum number remaining on that cast is three. For 21-011 the minimum is one. Ignoring newly introduced flags would predict two and zero. Both conflicts involve an initially clear edge and therefore do not count toward the primary prediction.

### Controls and limitations

The EOS-80 calculation classified the same baseline edges and gave the same aggregate counts. Direct conductivity interpolation at quarter scans gave identical primary aggregate counts, as did the 1/128-scan grid for the maximum number of removable baseline flags under linear contrast interpolation. Among nominal integer-shift contrasts the closest primary threshold margin was approximately 0.00000458 kg/m³ on 18-001, small compared with the assumed threshold. The secondary channel flagged 20 edges, of which 16 overlapped the 29 primary flags. The channels disagreed on 17 edges. Restricting to coincident baseline flags gave no L>G casts.

Only 18-001 produced L>G under the two positive sensitivity settings, one cast in each. At ±2 scans its edge 49 requires a shift ≥0.67872, whereas edge 53 requires one ≤−1.01171. At ±4 scans edge 49 also clears at shifts ≤−3.39864, permitting joint removal. At the lower threshold 0.005 and ±4 scans, edge 49 instead requires ≥3.03975 and edge 53 requires ≤−1.82917. Dropping that single cast erases both sensitivity findings. No conflict appeared at threshold 0.020 or ±8 scans.

Pressure reversals, finite thermal response, pump irregularities, vertical averaging, sampling phase, rounding and natural structure all remain possible explanations. The laboratory timing model omits many such effects. The computed contrasts are conditional on the recorded sensors and processing. Individual edge tests do not implement a validated physical overturn or Thorpe-scale classifier.

## Reproduce

Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 were used. GSW 3.6.20 and seawater 3.3.5 are pinned. The latter emits a deprecation warning and is used only for EOS-80 sensitivity. Run in this directory with assertions enabled.

```sh
python3 -m pip install --target vendor numpy==2.3.5 scipy==1.17.0 gsw==3.6.20 seawater==3.3.5
export PYTHONPATH=vendor
python3 -B solver.py
for c in 18 20 21
do
  python3 -B study.py "$c" >"roundtrip$c.txt"
  python3 -B check_density.py "$c" >"review$c.txt"
done
sha256sum -c SHA256SUMS
```

For optional retrieval in a separate copy, start with an empty inputs folder. Use `python3 -B fetch.py 18 20 21` then `python3 -B extract.py 18 20 21` before the scoring commands. This retrieves about 152 MB and rewrites logs and raw windows. Compare URL and hash fields if the archive has changed. Last digits and byte hashes can depend on numerical and compression libraries.

* log files record source name, hash, sensor serials, metadata, timing checks and exclusions. raw CSVs are gzip-compressed. Each row stores a pressure crossing and six space-separated vectors of 23 scans centered at index 11, in source units of minutes, dbar, °C and practical salinity. edge=1 marks an eligible comparison to the next row.
* edges tables report nominal contrasts, zero-shift channel and EOS comparisons, all closed admissible intervals for the primary threshold as lower:upper, and primary-channel contrasts at integer shifts −8 through 8. Empty intervals mean no shift cleared the edge.
* measures tables report cast-level counts, an optimizing shift d, and an independently optimizing shift at for the all-edge minimum. In coincident mode only the baseline objective is restricted to flags on both sensors. In direct mode interpolation is on conductivity, evaluated on quarter scans. Summary loo is the minimum number of conflict casts after any one omission. dense_misses counts cast discrepancies between the endpoint maximum and a 1/128-scan interpolation grid.
