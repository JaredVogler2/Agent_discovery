# Exact phase bounds for superposed periodic services

Take m independently phased lines with positive integer counts nᵢ per hour. Put L=lcm(nᵢ) and hᵢ=L/nᵢ, an integer period in ticks. A tick is 60/L minutes. In this reduced grid gcd(h₁,…,hₘ)=1. Indeed any common divisor larger than one would yield a smaller common multiple of all counts. Let S be the sum of squared circular gaps in ticks over one hour. A continuous uniform arrival has expected wait 30S/L² minutes, since a gap of d ticks occupies d/L of the hour and contributes d/2 ticks of conditional wait. Zero gaps have zero contribution. Convexity gives W≥30/Σnᵢ. Taking only the fastest line gives W≤30/max nᵢ.

## Which real offsets can maximize wait?

Join two lines when some pair of departures coincide. Every maximizer has a connected graph of such ties. The objective is continuous on the compact product of phase circles, so a maximizer exists. If its tie graph were disconnected, rotate the lines of one connected component together by a small amount u. No ordering between this component and the rest changes for |u| sufficiently small. The circular gaps at their boundaries change by ±u, while all other gaps are unchanged. At least two such boundaries exist. Consequently S is strictly convex on this open interval and cannot attain a maximum at u=0.

In a tie, two offsets differ by an integer number of ticks modulo L. Following a connected path shows that all phases of a maximizer are integral after one common rotation. Thus exhaustive integer enumeration gives an exact real-phase upper bound. The assertion concerns maxima, and need not apply to minima.

Integer rotations act on the labeled offsets modulo their periods. Each orbit has size lcm(hᵢ). To select one representative, first put phase 1 at zero. After choosing phases 1 through j−1, the remaining rotations are multiples of the lcm of those periods. Modulo hⱼ they generate all multiples of the gcd of that lcm and hⱼ. Choose phase j between zero inclusive and this gcd exclusive. This gives exactly Πhᵢ/lcm(hᵢ) representatives.

### A shorter list for triples

For a pair of lines there is a tie exactly when their phases agree modulo gᵢⱼ=gcd(hᵢ,hⱼ), by the integer congruence criterion. With three lines, g₁₂, g₁₃, g₂₃ are pairwise coprime because each common factor would divide all three periods. Two integral phase triples give the same class if and only if all three phase differences agree modulo the respective gᵢⱼ. Indeed the three prescribed changes of phase must come from a common rotation, a system of congruences soluble exactly under these pairwise conditions. All tuples of the three residues occur. One can set the first phase to zero, the second to the prescribed difference from the first, then solve two coprime congruences for the third. This gives g₁₂g₁₃g₂₃ classes.

A connected triple requires at least two zero residues. Count the all-zero tuple and each choice of one nonzero residue to obtain **g₁₂+g₁₃+g₂₃−2 candidates**. This argument, developed after seeing the registered results, also proves a general criterion for synchronized optimality. Full alignment maximizes the wait exactly when no one-residue candidate beats it. Calculating the energy of a candidate still requires evaluating its gaps or an equivalent formula.

## Pairs

For two lines connectedness means some departure is simultaneous, which brings the phases to full alignment by rotation. With periods u≥v and g=gcd(u,v), insert the slower line into the gaps of the faster one. Each insertion at position r within a gap reduces its squared length by 2r(v−r). At alignment r takes the values 0,g,…,v−g, each L/lcm(u,v) times. Summation yields

    S_pair = Lv − L(v²−g²)/(3u).

This applies also when L comes from a larger set of lines. Equal counts allow complete coincidence and equally spaced interleaving at opposite extremes.

## Closed form with two trips on the slow line

Use counts (2,b,c) with 2≤b≤c. Write S₀ for the aligned energy of the b and c lines in the L-tick hour. If b or c is even, all departures of the two-trip line coincide with departures of an even-count line at alignment. Adding departures never increases S. The pair bound therefore proves optimality of alignment.

Suppose b and c are odd. Put d=gcd(b,c), x=b/d, y=c/d. The three periods are A=L/2=dxy, B=2y and C=2x, and A is odd. We claim the maximum is

    S_max = S₀ − 2x.

First suppose lines B and C tie. Rotate to put an A departure at zero tied with B or C, possible by connectedness. Since gcd(B,C)=2, the B and C phases are both even. The second A departure is at the odd tick A, so it lies inside a B-or-C gap. If C coincides with A at zero, its neighbors of the second A departure are x ticks to either side as x divides A with odd quotient. A B departure can shorten at most one side strictly, since B≥2x. The other remains x and the short side is at least 1. The insertion costs at least 2x. This is attained by choosing C phase zero and B phase A−1 modulo 2y.

If B coincides with A at zero, B neighbors are y ticks to either side. Let the neighboring C departures be r and 2x−r ticks from the second A departure, 1≤r<2x. The product of the actual two distances is min(y,r) min(y,2x−r). If either distance was capped at y, this is at least y≥x. Otherwise it is at least 2x−1≥x. Again the insertion costs at least 2x.

If B and C never tie, each must tie with A at a different instant for connectedness. Both A departures are redundant. B and C now have opposite phase parity. In each joint B,C period the B insertions have moved from even residues modulo 2x to odd residues. The extra reduction compared with alignment is

    Σ_{j=0}^{x−1} 2[(2j+1)(2x−2j−1)−2j(2x−2j)] = 2x.

There are d joint periods, so the reduction 2dx is at least 2x. The three cases exhaust all maximizers.

At full alignment the second A departure splits a gap of length 2x in half, at cost 2x². The exact gain in maximal wait over full alignment is therefore

    30(2x²−2x)/L² = 15(1−d/b)/c² minutes.

This is positive precisely when b does not divide c, conditional on both being odd. Multiplying all counts by a positive integer k repeats the pattern k times at 1/k time scale, dividing every mean by k. See [extension checks](extension.txt) and the [independent sparse-line analysis](sparse.md).
