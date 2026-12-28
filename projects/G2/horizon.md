# How many observing cycles suffice?

Post-primary extension • 2026-12-28 UTC • [preregistered comparison](horizon-protocol.md)

Let P and Q count schedule repetitions in the two sampled periods and c=gcd(P,Q). Then h=P+Q−c complete observing cycles suffice to decide indefinite agreement, with all exposures starting in these cycles integrated to completion. This applies the [Fine–Wilf periodic agreement theorem](https://doi.org/10.1090/S0002-9939-1965-0174934-9).

Indeed, fix a positive affine map fitting all observed points of the prefix. For one scheduled offset, the transformed short sequence and the long sequence have periods P and Q and agree for h terms. Their common prefix has both periods and hence period c by Fine–Wilf. Since h≥max(P,Q), it contains a complete period of each, forcing agreement forever. Repeat at every offset using the *same* fitted map. A constant prefix cannot become nonconstant later. The converse is by restriction. Unknown or irregular offsets and noise fall outside this argument.

The classical worst-case horizon remains sharp inside the nonoverlapping box model. With one observation each tick, periods p and p+1, one-tick events and exposures, and both first events at p−1, the common prefix of length 2p−1 contains exactly one event. At tick 2p−1 the short event recurs alone. Two formerly identical baselines now differ, so no positive affine map works. Here h=2p. This sparse example works at arbitrarily small duty cycle.

[Fresh calculations](horizon.txt) used p=10 through 14 and q up to 16. The prefix test and both indefinite tests agreed in 738,080 cases. At h−1 cycles, 507 and 632 nonconstant aliases for one- and two-tick exposures respectively became distinguishable on the last cycle. Another 300 flat one-tick cases became distinguishable. The maximum difference between joint period and sufficient horizon was 180 cycles. All 51 examples in the separate sharpness family passed. These counts describe this grid only.

The full paired scan can thus stop at h. In the primary stress example a prefix uses 2(1009+1013−1)=4,042 pairs, compared with 4,044 separate template entries in the unshortened grouped scan. Pair and entry counts are different units. Neither establishes a runtime improvement. The comparison to 2,044,234 joint-period pairs alone would overstate the computational case for grouping.

Run `cd projects/G2 && python3 -B horizon.py` with CPython 3.12.14 and assertions enabled. [Code](horizon.py) generates the complete grid using no files beyond study.py. No random draws or external data.

## Result recheck

On 2026-12-28 Crossref metadata confirmed Fine and Wilf's original title. Crossref and arXiv searches for `"Fine-Wilf" "transit" aliasing` and `"Fine-Wilf" sampling astronomical period` returned broad results. First three titles per query included [Fine-Wilf graphs](https://doi.org/10.1515/9783110298161.661) and [Fine and Wilf words for any periods](https://doi.org/10.1016/S0019-3577(03)90076-0). OpenAlex returned 429 and Google Patents returned 503. No general periodicity or priority claim follows. The bound is a direct application of known theory.
