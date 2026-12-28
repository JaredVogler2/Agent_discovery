# When an extra bearing harmonic can identify the race

*Methods note for consideration in Mechanical Systems and Signal Processing. AI research draft pending review.*

## Abstract

Two drive-end bearing faults can predict the same envelope line despite independently measured shaft speed. At Case Western Reserve University's published orders, a carrier tolerance of about 0.352% permits the inner second harmonic and outer third harmonic to coincide exactly. Their integer multiples can then coincide indefinitely. We show that a third inner or second outer harmonic separates the two hypotheses under explicit sideband and resolution limits. In 19 eligible higher-load race recordings, 14 showed a shared peak. Eight had a unique qualifying companion, all correct. Four had conflicting companions and two had neither. Doubled peaks resolved none at the primary settings. A fundamental comparison had higher coverage. This is a limited test of harmonic identifiability when fundamentals cannot be relied on.

## Question

The [Smith and Randall benchmark](https://doi.org/10.1016/j.ymssp.2015.04.021) establishes the CWRU data as a setting for envelope diagnostics. A [recent preprint](https://doi.org/10.31224/9098) reports 36/40 correct race identifications by fundamental amplitude ratio, with failures concentrated at a medium outer fault. We knew that abstract before the study. Our question concerns what frequency **compatibility** alone can resolve when a detected line has more than one plausible harmonic assignment. We test nonfundamental companions while retaining fundamental comparisons. See [search scope](sources.md).

## Exact ambiguity and separation

Use frequencies in shaft orders (Hz divided by shaft Hz). CWRU [specifies](https://engineering.case.edu/bearingdatacenter/bearing-information) nominal inner and outer orders I=5.4152 and O=3.5848. A carrier b in a given recording may differ from its nominal by a relative amount ≤s. Each hypothesis uses its own single b across lines. This symmetric interval allows net effects of slip, geometry and speed uncertainty. It is not an estimate of any individual mechanism.

The central harmonics 2I=10.8304 and 3O=10.7544 first have intersecting carrier-derived bands at

    s = (2I−3O)/(2I+3O) ≈ 0.00352.

Choose any x in this intersection. The candidates b=x/2 and b=x/3 produce identical central lines nx for every positive integer n using harmonics 2n and 3n. This is an exact unlimited-harmonic construction. It says nothing about the presence or amplitudes of other lines. A speed measurement alone cannot resolve this coincidence.

At finite resolution we require a central anchor x compatible with both assignments. A candidate companion y must lie within ε of k b + m. We test central companions (m=0) against every rival harmonic k=1…7 and shaft sideband m=−1,0,+1. The primary s=0.015, ε=0.25 Hz divided by measured shaft Hz. To check all possible pairs analytically, write [L,U] for one carrier band and t for its anchor harmonic. For fixed k,m the following inequalities are necessary and sufficient.

    tL−ε ≤ x ≤ tU+ε
    kL+m−ε ≤ y ≤ kU+m+ε
    |y−m−kx/t| ≤ (1+k/t) ε

Indeed [L,U] and the two carrier intervals from the measured lines must intersect pairwise, which suffices for three intervals on a line. To check overlap between hypotheses, combine the inequalities for both. Require each affine lower bound on y to be at most each upper bound. The remaining inequalities bound x alone. [Rational enumeration](geometry.py) at the largest permitted ε (15/1600 shaft orders) excludes every rival for central inner k=3 and outer k=2, even extending m to ±2. Smaller ε tighten these inequalities. The [same check](geometry.txt) also shows that the doubled pair k=4 and 6 admits mutual confusion. With finite error, the carrier bands may truncate the two feasible sets differently at their edges, allowing some doubled-line calls.

## Measurements and decision

The CWRU [apparatus](https://engineering.case.edu/bearingdatacenter/apparatus-and-procedures) used a torque transducer/encoder with manually recorded speed. The speed is external to the vibration analysis, with no guarantee of within-run constancy. We used the [48 kHz table](https://engineering.case.edu/bearingdatacenter/48k-drive-end-bearing-fault-data), including the three ball sizes as controls. We [registered](protocol.md) all thresholds before signal tests and [corrected the file count](count.md) before acquisition. Loads 0 and 1 hp comprised development. We [froze results](development.md) before requesting the 2 and 3 hp files.

Each eligible run supplied its first four seconds. After mean removal, apply a fourth-order Butterworth 1–4 kHz bandpass forward and backward. Take the Hilbert envelope, remove its mean, multiply by a periodic Hann and compute the unpadded magnitude spectrum. A strict local maximum qualifies at ≥6 times the median amplitude over absolute offsets of 0.08 to 0.50 shaft orders. Take the strongest qualifying peak in the union of the two anchor bands, breaking ties in favor of lower frequency. Proceed only for a shared anchor. Intersect each carrier band with its anchor interval. Retain a candidate if any qualifying central companion fits its carrier and excludes all rival assignments. Exactly one surviving race gives a call. Absence of a peak does not refute the underlying fault.

Five 0 hp records were too short, including 174 with prefix 173. Development file 175 and confirmation file 217 contained multiple drive-end arrays. Both were excluded before any peak extraction. A [post-outcome integrity check](integrity.txt) found the entire X215_DE_time array duplicated between files 215 and 217. X217_DE_time in files 175 and 217 had matching length but different hashes. No exact full drive-end arrays were duplicated among retained files. Shared prefixes do not establish independence. No windows crossed load panels.

## Results

| Panel | Eligible races | Shared | Correct (3,2) | Wrong (3,2) | Correct anchored fundamentals | Doubled calls |
|---|---:|---:|---:|---:|---:|---:|
| Development | 14 | 12 | 11 | 0 | 10 | 0 |
| 2 hp | 10 | 7 | 4 | 0 | 7 | 0 |
| 3 hp | 9 | 7 | 4 | 0 | 5 | 0 |

The primary joint prediction required at least eight shared anchors, six correct companion calls including both races, and at most one wrong call. It passed. Two correct calls were inner and six outer. Coverage was 8/19 eligible races, 8/20 listed races and 8/14 shared anchors. Neither panel yielded a primary companion call on its six ball files, although one higher-load ball file had a shared peak. An independent [bin-domain check](review.md) used the same peak tables and reproduced the calls.

![Case labels by load. Called indicates a unique race and both indicates conflicting supporting peaks](panel.png)

The figure distinguishes missing shared anchors, neither companion present and conflicting companions. Clock positions follow table labels. Among the higher-load files, 111, 137, 138 and 241 supported both races through *different peaks*. Files 176 and 177 lacked qualifying companions despite shared anchors. Thus geometric separation for any one pair can coexist with ambiguity across peaks. For example, file 111 had anchor bin 1258 and competing companion bins 1887 and 839. Both race stories fit different subsets of the data.

The larger unanchored fundamental amplitude classified all 19 eligible confirmation race files correctly. It also assigned races to all six ball files. It was a forced two-way comparison within our bands, not a replication of the prior preprint. Anchored fundamentals resolved 12/14 shared races correctly. They abstained on files 138 and 151, with the latter identified by the nonfundamental companion.

At threshold four, one wrong race and one ball false call occurred on confirmation. Threshold eight gave 11 correct race calls without wrong calls. Relaxing the sideband range to ±2 left the main result unchanged. Halving the bin tolerance produced nine correct calls. At 0.5% and 3% carrier tolerance the main companion still gave eight correct calls. At 0.5% the doubled rule identified file 240, illustrating a boundary exception. These [sensitivities](results1.txt) were specified in advance. No retrospective threshold replacement was made.

## Limitations

The exact check concerns selected lines in a finite rival family. Other components, modulation patterns, time variation, coincident nuisance peaks and noise could defeat any label inference. The recordings are from one rig and repeat defect conditions across loads. A new load supplies a challenge to a fixed rule without establishing population independence. Small counts, uneven exclusions and overlap with published data limit interpretation. The method offers an explicit abstention test when the anchor is shared. The fundamental comparison had greater race coverage, so the evidence does not justify replacing it.
