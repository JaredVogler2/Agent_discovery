# Sharp convex-order bounds for counts in four consecutive positions of a binary cycle

Research draft, 28 December 2026. Authorship and priority remain open.

## Abstract

A binary cycle with a known number of ones and changes has a fixed table of nearest-neighbor transitions. How much can counts over four consecutive positions still vary? We construct two cycles whose counts, under a uniformly chosen starting position, bound every compatible count distribution in convex order. The same two words minimize and maximize the mean of every convex score, including squared deviations. A one-edge correction is necessary when two specified classes of singleton runs cannot achieve the bounds suggested by their degrees. Exhaustive enumeration verified the variance predictions in 469 classes for lengths 4–17. A prospectively specified extension verified all three convex-order inequalities in 277 additional classes at lengths 18–20. These counts summarize deterministic finite checks.

## 1. Motivation

Wet and dry days are often modeled by transitions [1]. Similarly, statistical physics uses fluctuations of local counts to characterize spatial structure [2]. In a periodic binary record, fixing the occupancy and transition table removes some flexibility but can leave substantial uncertainty. For example, two twenty-position records with ten ones and four runs of ones have attainable four-window count variances of 0.4 and 2. Both have six 11 and six 00 directed transitions and four of each cross transition.

![Two extremal words and their count distributions](figure.svg)

**Figure 1.** Held-out class with N=20, M=10, R=4. For counts 0 through 4, the lower word yields frequencies (0,4,12,4,0) and the upper word (4,4,4,4,4). Each bar summarizes all twenty circular starts.

Cai [3] and Willms [4] give general formulas relating periodic correlations to runs. A separate literature studies minimal sums of Bernoulli variables in convex order [5]. Here the four bits must occur as consecutive positions of a single deterministic cycle with prescribed first-order counts. The proposed contribution is a simultaneous lower and upper construction for this restricted class. The correlation calculation and hinge representation of convex order are established tools.

## 2. Definitions and theorem

Let X be a cyclic binary word of length N≥4 containing M ones. Each color has R runs in a mixed word, with 1≤R≤min(M,N−M). Constant words are trivial and use R=0. At position i let Yᵢ count ones from i to i+3 inclusive, with indices modulo N. The random variable Y selects one of these N values uniformly. In particular E[Y]=4M/N. Write Jⱼ=∑ᵢ(Yᵢ−j)₊ for j=1,2,3.

**Theorem.** The following two choices give simultaneously attainable minima and maxima for all three Jⱼ, hence for E[f(Y)] for every convex f. Apply each rule to both occurrence counts C=M and C=N−M.

|Endpoint|Singleton runs s of that color|Doubleton runs t of that color|
|---|---|---|
|Lower|max(0,2R−C)|max(0,3R−2s−C)|
|Upper|R−1{C>R}|R−s−1{C>2R−s}|

Use x,y for the singleton counts of ones and zeros respectively, S=x+y, and T for the total doubleton count. The braces after 1 denote an indicator. Let A count edges joining singleton runs on the alternating cycle of 2R runs. Count both edges for R=1. Choose

- A = 2 min(x,y) − 1{0<x=y<R} at the lower endpoint.
- A = 2 max(0,x+y−R) + 1{x+y=R and xy>0} at the upper endpoint.

With Z₀ and Z₄ the totals of pure zero and pure one windows respectively, compute the pure-window total of each color as C−3R+2s+t. The three corresponding hinge totals are

    J₁ = 4M−N+Z₀,    J₂ = 2M−4R+2S−A,    J₃ = Z₄.

Equivalently the squared count total is H=16M−20R+2(4S+T−A). The variance is H/N−(4M/N)².

## 3. Proof

**Reduction.** For a mixed word, each run of length L contributes (L−3)₊ pure four-windows of its color. Summing yields the formula for each Z. The J₁ and J₃ identities follow from their definitions.

Set Bₕ=∑ᵢ XᵢXᵢ₊ₕ and δᵢ=Xᵢ₊₁−Xᵢ. Then B₀=M, B₁=M−R and ∑ᵢ δᵢδᵢ₊ₕ=2Bₕ−Bₕ₋₁−Bₕ₊₁. At lag one, adjacent changes face opposite ways and yield −S. At lag two, a pair of changes with no intervening change encloses a doubleton, while a triple of changes encloses adjacent singletons. The respective contributions sum to −T+A. Thus B₂=M−2R+S and B₃=M−3R+2S+T−A. Expanding H=4M+2(3B₁+2B₂+B₃) gives the claimed formula. Since H=4M+2(J₁+J₂+J₃), substitution gives J₂. This reduction is a short instance of the periodic run method [3,4].

**Length allocation.** Each of R positive lengths must consume at least one position. The remaining C−R positions can break at most C−R singletons and, if positive, must break at least one. This gives the two endpoint values for s. At the lower endpoint distribute lengths as evenly as possible, so all are floor(C/R) or ceil(C/R). At the upper endpoint leave R−1 lengths at one and assign the remainder to one run. Counting the lengths equal to two gives the stated t. Equalizing two lengths that differ by at least two cannot increase the sum of (L−3)₊, by convexity. Transferring excess onto the largest length cannot decrease it. Thus these choices bound each Z in the desired direction.

**Adjacency.** Select singleton vertices on an alternating cycle. At most 2 min(x,y) edges can join two selected vertices. When x<y, take x consecutive positions of the first color in their cyclic order and select all opposite neighbors, at most x+1 positions. Fill out the remaining selected vertices arbitrarily in the second color. For x>y interchange colors. For x=y with 0<x<R, equality in the degree bound would force closure of the selected set under all neighbors, impossible on a connected cycle. A contiguous arc of 2x vertices misses just one edge. The empty and complete selections are immediate. This proves the lower endpoint's adjacency choice. Replacing the selected second-color set with its complement gives A_min(x,y)=2x−A_max(x,R−y) and the other formula. The resulting selection can accept any assignment of the remaining run lengths of each color.

**Joint attainment.** Each extremal adjacency function increases by at most two when either singleton count increases by one. Adding a vertex adds at most two edges, and removing one deletes at most two. Consequently the minimum and maximum possible 2S−A at given singleton counts are nondecreasing separately in those counts. The chosen length allocations therefore also optimize J₂ after arranging the singleton positions. They already optimize J₁ and J₃ independently of order. Finally f(y) on 0,…,4 equals its affine extrapolation from 0 and 1 plus ∑ⱼ [f(j+1)−2f(j)+f(j−1)] × (y−j)₊. The coefficients are nonnegative and the affine expectation is fixed. This proves simultaneous optimality.

## 4. Verification

We first registered a variance test ([protocol](protocol.md), commit aa9b9d4). Direct counts on all 262,128 labeled words of lengths 4 through 17 gave zero maximum absolute error in the identity and both endpoints. Of 469 feasible classes, 274 had positive range. Ignoring the unit corrections loosened the lower endpoint in 12 classes and the upper in 78, always by 2 in H. The largest observed variance span was 26/17, attained for example at (17,9,4). A separate [review](review.md) checked all class sizes and extrema by a prefix recursion.

The convex-order conjecture arose **after** this sweep. Its [separate protocol](convex-protocol.md) was committed at 3d14874 before testing lengths 18–20. A bit-mask implementation computed three hinge sums for every one of 1,835,008 words. Explicit endpoint words attained the observed coordinatewise extrema with zero maximum residual in all 277 feasible classes. Each hinge varied in 91 classes simultaneously. Dropping the adjacency correction loosened the lower J₂ in 8 classes and upper J₂ in 42. A [separate prefix calculation](extension-review.md) checked the same witnesses and class sizes after seeing the aggregate results. Figure 1 illustrates one class with three nonzero ranges. These computational tests look for implementation and reasoning errors. The general claim rests on the proof.

## 5. Limitations and conclusion

Only a uniform circular start produces this distribution. In the five-letter word 00001 the ordinary nonwrapping squared count sum changes from 1 to 2 after a one-place left rotation. The cyclic sum remains 4. On real precipitation records a calendar seam, missing measurements, threshold selection and seasonality can each change the problem. Neither an empirical climate finding nor a statement about longer windows follows. The theorem does not require each value between endpoints to be attainable. Its practical use is to quantify the ambiguity of a four-position summary when only the transition table survives.

## References

1. J. Medhi. [A Markov chain model for the occurrences of dry and wet days](https://doi.org/10.54302/mausam.v27i4.2628).
2. S. Torquato, J. Kim and M. A. Klatt. [Local Number Fluctuations in Hyperuniform and Nonhyperuniform Systems](https://doi.org/10.1103/PhysRevX.11.021028).
3. K. Cai. [Autocorrelation-Run Formula for Binary Sequences](https://arxiv.org/abs/0909.4592v2).
4. J. Willms. [Autocorrelations of Binary Sequences and Run Structure](https://doi.org/10.1109/TIT.2013.2259293).
5. A. Mutti and P. Semeraro. [Symmetric Bernoulli distributions and minimal dependence copulas](https://arxiv.org/abs/2309.17346v3).

## Data and editorial status

The [reproduction guide](README.md) links the code and generated evidence. A short combinatorial note could suit *Discrete Mathematics* or *The Electronic Journal of Combinatorics* after an independent priority assessment. Generality beyond width four and possible earlier formulations in Markov type classes are open editorial concerns. No submission has been made.
