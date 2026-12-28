# Two shutter lengths, a signed harmonic invariant and one clock residue

## 1. Model and exact observables

Let the signed frequency in cycles per row be y=n+x, with −4≤n≤4 an integer and 0<x<1/2. Physical frequency is |y|/d, where d is the time between successive row starts. Write the oscillatory signal as the real part of two complex exponentials with nonzero coefficients a,b at signed orders y and 2y. Negative y just conjugates the positive-frequency representation. Arbitrary positive frame gains g_j and frame-constant offsets are allowed. The same waveform, row spacing and phase evolution must persist through both exposures. Frame j starts at t_j measured in row periods, with t_1=0 and t_2=ρ=T/d. Its exposure length in these units is l_j, with l_1=1 and l_2=α=4/5.

Averaging one exponential over a rectangular exposure multiplies the row-start value by

    G(w) = (exp(2πiw)−1)/(2πiw) = exp(iπ{w}) sin(π{w})/(πw),

where w is cycles per exposure and braces denote fractional part in [0,1). For a real row sequence use the convention

    offset + A_j exp(2πixr) + B_j exp(4πixr) + conjugate terms.

Here r is the zero-based row index. Direct integration gives

    A_j = (g_j a/2) exp(2πiy t_j) G(l_j y)
    B_j = (g_j b/2) exp(4πiy t_j) G(2 l_j y).

For the exact noiseless theorem exclude x=1/4,1/3,1/5,2/5. The first frame has four distinct nonconstant lines at ±x, ±2x modulo one, all with nonzero coefficients. The first two exclusions prevent coincidences. A swap of fundamental and harmonic requires 4x=±x modulo one, prevented by the other exclusions and x≠1/3. Nine consecutive rows suffice for uniqueness in the model. Two competing first frames together have at most nine distinct exponentials including the constant. Their difference vanishing on nine rows implies every coefficient vanishes by the Vandermonde determinant. Equal line sets then imply equal x. The second-frame coefficients in that basis are unique even when one is zero. At α=4/5 a fundamental transfer zero would require 4(n+x) divisible by 5, hence x=1/4 within the stated interval, already excluded.

For a nonintegral w observe that G(2w)=G(w) exp(iπw) cos(πw). It follows that

    G(2w) conjugate(G(w))² / |G(w)|³ = sign(w) cos(π{w}).

The quantity J_j=B_j conjugate(A_j)² / |A_j|³ thus equals

    [ b conjugate(a)² / |a|³ ] sign(y) cos(π{l_j y}).

This is a normalized harmonic phase product. Unknown gains and start phases cancel. J_1 cannot vanish. Since cos(πu) is strictly decreasing on 0≤u≤1,

    J_2 / J_1 = cos(πu)/cos(πx),   u={αy}

recovers u, including u=1/2 if the second harmonic disappears in frame two. Only the fundamental transfer zero prevents forming J_2. The signs of y in the two fundamental transfers cancel in their ratio, so

    arg(A_2/A_1)/(2π) = ρ y + (u−x)/2  modulo one.

This recovers v={ρ y}. No phase unwrapping of the original source is required.

## 2. Sharp timing boundary and feature robustness

At fixed x distinct orders n,m can give the same u only if their difference is a multiple of five. The sole positive possibility is 5. There are four such unordered pairs, each with opposite signed frequencies summing in absolute value to 5. At nominal ρ₀=1000.5 their v residues are half a cycle apart. Perturbing ρ separately for each competing explanation by at most δ changes relative phase by at most 5δ. Therefore δ<0.1 suffices.

This is sharp for these orders. At x=0.3 take y=−0.7, y'=4.3 and ρ=1000.4. Differences in y, αy and ρy are integers. In either frame and for either harmonic the transfer changes by the common real factor y/y'. Rescale both signed input coefficients by y'/y, keeping the same frame gains and measured offsets. The entire observation is unchanged. Coefficients can be small enough to maintain positive illumination. The same construction works with integer ρ and this pair, or with any integer exposure lengths, integer ρ and two orders one apart. Thus adding more integer-line exposures need not cure aliasing.

If the second harmonic is absent there is a separate collision at nominal timing uncertainty. Take x=0.3, y=2.3, y'=4.3. The two u values are 0.84 and 0.44. Set ρ=1000.5 and ρ'=1000.5+0.2/4.3. The 0.2 cycle change in the frame-start phase compensates half the u difference. Rescale the fundamental by y'/y and the second gain by sin(0.84π)/sin(0.44π). These gains remain positive. [Direct antiderivative checks](checks.py) verify all four examples numerically.

For the conditional feature test two hypotheses fitting the same estimates have x difference ≤2·10⁻⁵ and circular u,v differences ≤0.04 and 0.05. Even with independent α errors up to 0.001, a difference not divisible by five has u distance at least

    0.2 − 0.8·(2·10⁻⁵) − 9·0.001 > 0.04.

For difference five the v distance is at least

    0.5 − 1000.5·(2·10⁻⁵) − 0.06·(5+2·10⁻⁵) > 0.05.

These bounds follow by the triangle inequality on the circle. [Rational checks](checks.txt) cover all 36 pairs. This is conditional on valid feature estimates. A nearby fundamental transfer zero or a tiny harmonic can make estimation ill-conditioned. Pixel-level bounds below require exactly α=4/5.

## 3. Conservatively eliminating candidate orders

Suppose each normalized row value differs from the ideal by at most ε. On the original 256-row Fourier grid, assume the registered nondegenerate frequencies and |b/a|≤0.4. Then |B_j|/|A_j|=|b/a| |cos(π l_j y)|≤0.4. The ideal largest positive first-frame DFT modulus after excluding DC belongs to the fundamental. DFTs normalized by the row count have coefficient errors at most ε. A gap exceeding 2ε between the two largest observed positive bins therefore identifies the true bin. Otherwise the procedure abstains. Use the complex index 2j in the **full** spectrum for the second harmonic, even past Nyquist.

Given complex coefficient estimates, each within a disk of radius E_j for frame j, clear the denominators in the harmonic relation. The following products must agree:

    B_2 conjugate(A_2)² |A_1|³ cos(πx)
    B_1 conjugate(A_1)² |A_2|³ cos(πu).

For a product of estimated factors z_i with error radii e_i, the error is bounded by the product of (|z_i|+e_i) minus the product of |z_i|, by expansion. This also holds for repeated or conjugated factors and moduli. If the complex difference exceeds the sum of these bounds, reject. The weaker unsigned test compares the two moduli. For timing, a disk that avoids zero gives angular radius arcsin(E_j/|estimated A_j|) by tangency. Add both radii divided by 2π and the clock allowance 0.06|y| to test the observed phase difference modulo one. If either disk contains zero, skip the timing test. Both tests are necessary conditions. Survival does not guarantee a feasible waveform.

## 4. Bounding continuous frequencies

Use N=512 and x in [0.06,0.23], [0.27,0.31] or [0.36,0.44]. The circular separation between any two of 0, ±x, ±2x is at least 0.06. This follows by checking the distances of kx from integers for k=1,...,4 on those intervals. Line swaps at 1/5 or 2/5 are immaterial here since the first harmonic dominates. The transfer G(0.8y) never vanishes in these guarded intervals.

**Peak localization.** A line at distance z∈[0,1/2] cycles per row from a DFT bin contributes the Dirichlet modulus |sin(πNz)|/(N sin(πz)), with value one at zero. A constant contributes nothing to non-DC bins. In either frame let A denote the absolute value of its fundamental coefficient, and M the largest observed positive non-DC DFT modulus. At the nearest bin the desired line contributes at least (2/π)A. The combined magnitudes of the other three coefficients are at most 1.8A, each at distance at least 0.06−0.5/N. Hence

    M ≥ [2/π − 1.8/(N sin(π(0.06−0.5/N)))] A − ε > 0.60 A − ε.

At a positive bin at least 1/N from x, at most one of the four lines can be strictly closer than 0.03. The negative fundamental cannot be that close to the positive half-spectrum. A nearby positive fundamental contributes at most A/(N sin(π/N)), which is less than 0.4A. Either nearby harmonic contributes at most 0.4A. Bounding the rest by their combined magnitude at distance 0.03 gives an upper bound

    [0.4 + 2.8/(N sin(π·0.03))] A + ε < 0.46 A + ε.

Combining both inequalities at such a peak forces M≤(0.60+0.46)ε/(0.60−0.46)<10ε. Thus a first-frame peak exceeding 10ε fixes a window of radius 1/N about the maximizing bin. Otherwise the decoder returns all orders. A window on x by itself cannot remove any n under the order prior.

**Subdividing the window.** Intersect with the guarded domain. Within one component use midpoint t and halfwidth h. Center row indices at r−(N−1)/2. The true complex coefficients acquire factors exp(2πix(N−1)/2) and its square. They cancel in the phase product and between frames. In particular the relative frame phase still uses the **row-start** timing difference. There is no additional midpoint shift from centering the fit.

Approximate the clean signal by the five columns at t with those true centered coefficients. Each exponential at harmonic k changes by at most 2πk h |r−(N−1)/2|. The two conjugate pairs and |B_j|≤0.4|A_j| imply a framewise RMS bound including the observation error of

    Δ_j = ε + 4π·1.8 h sqrt((N²−1)/12) (M_j+ε)/0.60.

If the least-squares residual RMS exceeds this, discard the whole box. For the normalized Gram matrix of the midpoint columns, the diagonal equals one and each off-diagonal modulus is at most 1/(N sin(π·0.06)). Its least eigenvalue is at least λ=1−4/(N sin(π·0.06))>0. Applying the pseudoinverse to a residual with norm at most sqrt(N) Δ_j bounds the error of each estimated coefficient by Δ_j/sqrt(λ).

**Terminal test.** Within the box, x differs from t by at most h and u differs from {0.8(n+t)} by at most 0.8h without wrap. A wrap would require 4x integral, impossible on any guarded component. Consequently use πh and 0.8πh as additional radii for the two cosine factors in the product tests. The predicted phase in cycles at nominal timing has derivative 1000.5+(0.8−1)/2=1000.4 with respect to x. Inflate the timing allowance to 1000.4 h + 0.06(|n+t|+h), plus both angular errors. No false exclusion is possible in exact arithmetic. The program records per-order hulls of the accepted boxes. These can bridge holes, including gaps between guarded components. The actual inclusion check uses the boxes before taking hulls.

**What is guaranteed.** Exact arithmetic and bounded model errors imply inclusion of the true pair (n,x). A singleton gives an identified order, not an exact frequency. For an x interval [l,r] at a surviving n, take the min and max of |n+x| there and divide by d_max and d_min respectively. Combining these bounds over all surviving boxes gives a conservative physical frequency range. The implementation uses double precision with tolerance inflation, without directed rounding. Synthetic checks establish observed coverage on their stated inputs only. No uniform finite-bit singleton claim follows as either harmonic can be arbitrarily weak.
