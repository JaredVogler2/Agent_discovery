# G2R2 · Identifying a first-order lag from order information on a ramp

[Protocol](protocol.md) · [Draft](manuscript.md) · [Sources](sources.md)

Run from the repository root with CPython 3.12.14, standard library only

```sh
cd projects/G2R2
python3 -B study.py && python3 -B figure.py && sha256sum -c checksums.sha256
```

No external observations, fitting data, random inputs, seeds, network dependencies or imported third-party code. All observations are deterministic synthetic examples. No additional licensing or intellectual property claims made. Output hashes refer to the recorded platform. Floating point strings can change slightly with the math library.

- [Exact cases](exact.csv) use five times and the corresponding sequence of digits. The feasibility mask runs from q=1/16 through 15/16 in order. Each bit checks both the inequality test and an independently enumerated set of possible state orderings.
- [Simulated samples](samples.csv) are in increasing time order on [0,T] with N equal subintervals. Mode bounded uses plus then minus 0.001 alternately, with declared uncertainty radius 0.001 in reported units.
- [Single-period results](intervals.csv) compare full and adjacent-only constraint sets. Endpoints are infima and suprema on [1/64,8]. Widths are log base two of their ratio. Skipped counts refer to the additional numerical grid test within 10⁻⁸ of endpoints. [Two-period results](joined.csv) use separate nuisance parameters and a common time constant. Gain is the smaller individual width minus the joint width.
- [Crossing checks](crossings.csv) include nested pairs, largest absolute mismatch between paired latent values and recovered lag. [Figure 1](intervals.svg) shows one registered schedule.

The installed script is a study reproducer. Its numerical interval routine assumes a nonempty feasible set for the registered synthetic curves and uses bisection with ordinary floating-point arithmetic. The exact rational finite test includes infeasible cases. It is not a validated calibration tool.

See the [independent assessment](review.md). Its additional checks can be reproduced from this directory using `python3 -B review_check.py`.
