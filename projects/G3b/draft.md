# How different can the longest empty runs be when all cyclic pair counts agree?

*Short mathematical note for review. Priority and authorship unresolved.*

## Abstract

For two periodic binary patterns with identical counts of occupied pairs at each lag, the difference in longest empty runs is strictly less than half the period. The constant is best possible even at fixed minimum spacing and without requiring the patterns to be complements or to lie on a proper sublattice. At half the maximum packing density we give upper and lower bounds differing by at most one less than the minimum spacing. They coincide for unit spacing or a square number of occupied sites. The upper bound is exact if only lags below twice the minimum spacing are given. Exhaustive tests across 30 parameter choices found that the full-data maximum always equaled the lower bound. A residue argument extends equality to every k with 2[p(c−p)−k] ≤ p−1 for c = ⌈2√k⌉ and p = ⌊c/2⌋. General equality remains conjectural.

## Problem and prior work

On a circle of N lattice sites let $C_A(t)$ count ordered pairs $(a,b)$ in an occupied set A with $b-a=t$ modulo N. Two sets with identical counts for every lag are homometric. Since $C_A(0)=|A|$ the number k of occupied sites agrees. For an ideal point lattice, the squared magnitude of the discrete Fourier transform of the occupancy indicator is the Fourier transform of C, by direct expansion. Pair data can therefore leave geometric uncertainty even in ideal diffraction.

Complementation at half occupancy is a classical construction [1]. Two-point degeneracy and differences in pore or chord statistics are well known [2,3]. We ask how much the largest empty region can vary. Let $g(A)$ be the largest clockwise spacing of consecutive occupied sites, using N for a singleton. The largest empty run is $g(A)-1$. Its absolute difference between two sets is therefore $D=|g(A)-g(B)|$. Require every spacing at least h. Assume a nonempty proper occupancy in all cases.

## A universal bound

**Proposition 1.** $D/N<1/2$.

Suppose $g(A)=M\ge g(B)$. For $M\le N/2$ the result follows from $g(B)>0$. Otherwise A lies in an arc of length $d=N-M<N/2$, so all pairwise shorter distances are at most d. The same holds for B by equality of C. Fixing any point of B confines the whole pattern to the centered arc of length $2d$. Thus $g(B)\ge N-2d$ and $D\le d<N/2$.

## Finite sharp results at half packing

Set $N=2hk$, $k\ge2$. Let $D_{\rm full}$ denote the largest D over homometric pairs and $D_{\rm short}$ the largest D requiring equality only through lag $2h-1$ including lag zero. Identical pairs are allowed for a zero maximum.

**Proposition 2.** With maxima over the integers $1\le r\le k$,

$$L=h\max_r (k+1-r-\lceil k/r\rceil)\le D_{\rm full}\le D_{\rm short}=U=\max_r \big[h(k+1-r)-\lceil hk/r\rceil\big].$$

In particular $0\le U-L\le h-1$ by comparing ceiling terms at each r. For $h=1$ this gives equality. For $k=s^2$ the arithmetic-geometric mean inequality $r+k/r\ge2s$ with equality at $r=s$ gives $D_{\rm full}=h(s-1)^2$. Equivalently $L=h(k+1-\lceil 2\sqrt{k}\rceil)$, since positive integer factors with sum t have maximum product $\lfloor t^2/4\rfloor$.

*Upper bound.* Positive lags below $2h$ detect consecutive gaps only. The short data therefore fix the entire multiset of gaps below $2h$. At least one gap is large by averaging. If r gaps are large and their combined length is R, then $R\le2hk-h(k-r)=h(k+r)$. A largest gap lies between $\lceil R/r\rceil$ and $R-2h(r-1)$. The difference is nondecreasing in R, giving U after substitution.

*Sharpness for short data.* Use $k-r$ gaps equal to h in both patterns. In the first, set $r-1$ remaining gaps to $2h$ and place the whole remainder in the last gap. In the second, distribute $h(k+r)$ as evenly as possible over r gaps. These gaps are all at least $2h$, so the short signatures agree and the difference attains the bound for this r. Take a maximizing r.

*Full-data lower bound.* On $2k$ sites choose r occupied runs with balanced positive lengths summing to k. Separate them by vacant runs of lengths $k-r+1,1,\dots,1$. Compare with the complement. Expansion of the indicator product gives $C_{A^c}(t)=2k-2|A|+C_A(t)=C_A(t)$. Longest vacant runs in the two configurations differ by $k-r+1-\lceil k/r\rceil$. Multiply all site indices and the period by h. All original gaps scale by h, ordered-pair counts agree at multiples of h and vanish at other lags. This gives L.

![Complementary patterns of length 32](figure.svg)

## Approaching the universal ceiling without direct complementation

Fix h and choose $k=s^2$, $r=s\ge2$ in the preceding undilated construction. Replace each cell by $w=2h+1$ sites. Place points at offsets 0 and h only in occupied cells of each respective pattern. Each old pair at lag t contributes the same four differences $wt,wt,wt-h,wt+h$ in each pattern. The resulting sets are homometric, with $2k$ points each in a period $2kw$. They are not complements because their combined count is below the period. Within-cell spacing is h and intercell distances between consecutive points have the form $wq-h$ for an old spacing q. Each cell pattern has adjacent occupied cells. Thus its occupied-site differences include h and w, which are coprime, ruling out support on a proper sublattice. Different largest gaps exclude rotations and reflections. The resulting contrast is

$$\frac{D}{N}=\frac{w(s-1)^2}{2ws^2}=\frac{(s-1)^2}{2s^2}\longrightarrow\frac12.$$

This gives a fixed density $1/(2h+1)$ for each h. It does not claim sharpness at every prescribed density or rule out generation by a common motif.

## Extension beyond squares

The [follow-up theorem](residue.md) establishes equality for 25,087 of the 49,999 occupancies from 2 through 50,000, including the square cases. If one pattern has an extreme void then its other spacings have little total excess over their compulsory lengths. The resulting restriction on residues modulo h transfers through the pair counts and rules out sufficiently small maximum spacing in its partner. See the [proof and stronger criterion](residue-review.md).

## Finite checks

The [registered protocol](protocol.md) fixed the designs and separated the possible equality $D_{\rm full}=L$ from the proved bounds. We enumerated positive cyclic gap compositions modulo rotations and reversals, grouped by full and truncated directed counts, and retained the orbit representatives attaining each class's extreme gaps. We checked the total ordered composition count after restoring symmetry multiplicities. An independent [necklace enumeration](review.md) used shorter chord counts. Both methods agreed over 410,858 representatives across all 30 designs. Separately 131,036 nonempty proper binary sets through period 16 were checked with bit operations, agreeing in all 12 overlapping designs. The [motif grid](motifs.csv) passed every check for $h=1,\ldots,5$ and $s=2,\ldots,12$.

|h|k tested|Designs|Full below short|Example k|Full maximum|Short maximum|
|---:|---:|---:|---:|---:|---:|---:|
|1|2–10|9|0|9|4|4|
|2|2–9|8|3|7|4|5|
|3|2–8|7|4|8|9|10|
|4|2–7|6|3|7|8|10|

There were 5,872 full-signature classes with positive range. Every full maximum equaled L and every short maximum equaled U in this grid. In all 30 designs U improved strictly over ignoring pair information, whose spread is $N-(k-1)h-\lceil N/k\rceil$. The ten cases with $U>L$ demonstrate that longer lags can matter. The checks are deterministic and do not give a sampling confidence level.

## Limits and next test

The unsolved case is the exact full-data maximum for arbitrary nonsquare k and h greater than one when the ceiling terms differ. A decisive next step is to restrict candidate gap words exceeding L by fixing their common short-gap multiset and pruning partial longer-lag counts, then seek a counterexample at larger parameters. The results concern exact site occupancy and lag counts. No measurement noise model, transport experiment or estimate of material performance is implied. A discrete geometry or crystallographic methods note could be considered for *Discrete Applied Mathematics* or *Acta Crystallographica Section A* after checking equivalent results on cyclic rhythms and discrete tomography.

## References

1. [Jedrzejewski and Johnson, The Structure of Z-related sets](https://arxiv.org/abs/1304.6608), including Patterson's complement theorem.
2. [Gommes, Jiao and Torquato, Microstructural Degeneracy associated with a Two-Point Correlation Function and its Information Content](https://arxiv.org/abs/1205.3382).
3. [Skolnick and Torquato, Understanding Degeneracy of Two-Point Correlation Functions via Debye Random Media](https://arxiv.org/abs/2107.12856).

[Prior-art log](sources.md) · [Reproduction](reproduce.md) · [Raw extrema](raw.csv)
