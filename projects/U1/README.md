# U1 • Bearing harmonic ambiguity

[Methods note](draft.md) · [Protocol](protocol.md) · [Metadata correction](count.md) · [Development freeze](development.md) · [Prior work](sources.md) · [Independent check](review.md)

Among 19 eligible higher-load race files, 14 had an ambiguous harmonic anchor. The nonfundamental pair resolved eight with no wrong calls. Anchored fundamentals resolved 12. Doubled harmonics resolved none at primary settings. The model covers a specific family of frequency assignments. It cannot establish fault causes from isolated peaks.

## Reproduce from archived peak tables

Python 3.12.14. Core compatibility and geometry checks use the standard library. For the chart use matplotlib 3.10.8. No randomization.

```sh
sha256sum -c SHA256SUMS
python3 -B geometry.py > geometry.txt
for i in 0 1; do
  python3 -B analysis.py "$i" > "results$i.txt"
  python3 -B independent.py "$i" > "independent$i.txt"
done
python3 -B figure.py
sha256sum -c SHA256SUMS
```

Panel 0 is development and panel 1 confirmation. runs files record URLs, SHA-256 of MAT downloads, field names where unique, RPM, length, eligible 4-second SHA-256 and status. The signal hash uses little-endian doubles. Status signal indicates insufficient length here. Status unavailable with fields indicates ambiguous arrays, not missing downloads. Peak files list strict maxima up to 26 shaft orders, indexed by 0.25 Hz bins. Background is the local median. Calls files contain the unanchored larger fundamental, anchor bin, shared flag, three call types and their supporting bins. Dashes mark abstentions. In independent output IO indicates support for both. In results files B and ball are control summaries. The counts labeled wrong there indicate any race assignment. In geometry.txt each row gives carrier tolerance in thousandths, tolerance multiplier, companion type, target race and possible rival harmonic/sideband pairs at the widest bin in the RPM range.

## Optional acquisition and waveform processing

The [Case Western Reserve University Bearing Data Center](https://engineering.case.edu/bearingdatacenter/48k-drive-end-bearing-fault-data) supplied public research downloads. The pages reviewed do not specify a standalone redistribution license. Only derived peak measurements, analyses and retrieval metadata are provided. Waveforms stay in an ignored scratch directory. Requires curl, SciPy 1.17.0 and NumPy 2.3.5. Use a fresh working copy if downloads may have changed.

```sh
python3 -B prepare.py 0
python3 -B prepare.py 1
python3 -B integrity.py > integrity.txt
python3 -B signal_check.py > signal-check.txt
sha256sum -c SHA256SUMS
```

Then repeat the peak-table commands. Floating-point spectra and image bytes may vary by software build. [Integrity output](integrity.txt) hashes full drive-end arrays and the two columns of X217 in file 175. The integrity check followed scoring and never reintroduced excluded files.
