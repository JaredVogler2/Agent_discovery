# Z2 • Wheel and rail harmonics at one wavelength

[Manuscript](draft.md) · [Primary registration](protocol.md) · [Proof](proof.md) · [Independent review](review.md) · [Magnitude follow-up](magnitude-plan.md) · [Design follow-up](design-plan.md) · [Design proof](design.md) · [Prior work](sources.md)

Three passes with opposite cyclic order of the encoder phases identify both complex wheel ratios in the ideal model. In the same order a geometric threshold separates possible ambiguity from stable recovery. Exactly at contact the complex ratios have a sharp cube-root bound and amplitudes a square-root bound. The synthetic test exposes severe overconfidence under unmodeled differential transfer drift. No train data or validated safety labels.

## Reproduce offline

From this directory use Python 3.12.14 with NumPy 2.3.5, mpmath 1.3.0, Matplotlib 3.10.8. These are local generated inputs with no external data or software vendored. No separate third-party dataset license applies. All angles in radians. Commands regenerate the evidence and outputs.

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B generate.py
python3 -B score.py > summary.txt
python3 -B boundary.py > boundary.txt
python3 -B independent.py > independent.txt
python3 -B magnitude.py > magnitude.txt
python3 -B design.py > design.txt
XDG_CACHE_HOME=/tmp/z2cache MPLCONFIGDIR=/tmp/z2mpl python3 -B figure.py
sha256sum -c checksums.txt
```

- [inputs.csv](inputs.csv) gives three rows per case, PCG64 seed 260228. Fields b,beta and d,delta are polar amplitude-angle pairs like q,q_angle and s,s_angle. Drift is a phase increment, x_random and y_random are angles in the random schedule, g1,g2 are fractional slips, encoder1,encoder2 are phase errors, noise1,noise2 are noise angles. Matched sets slips to zero. Only drift mode uses the phase increment.
- [details.csv.gz](details.csv.gz) lists each fit with condition number, true and fitted modulus, complex disk radius, absolute complex error, unguarded binary label and decision flag. [scores.csv](scores.csv) counts individual axle fits, unguarded errors, issued labels, issued errors and complex disk misses by group. Equal is assigned to cases 0–255. Independent includes chance equalities. [summary.txt](summary.txt) reports case-level standard errors.
- [boundary.txt](boundary.txt) gives original ratio gaps. [independent.txt](independent.txt) uses reduced ratios divided by 1−az, so its cubic constant differs. [magnitude.txt](magnitude.txt) gives both modulus gaps and ratio gaps. [design.txt](design.txt) gives cap, comparisons, optimum, ties. Figure and details digests may depend on fonts, compression library or numerical backend. Use scores and high precision outputs for substantive comparison.
