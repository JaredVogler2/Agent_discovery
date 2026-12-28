# Three passes with unknown complex gains

Consider one spatial frequency and the noiseless model of [the protocol](protocol.md). Phases x,y have modulus one, 0<ρ<1, and s and q are nonzero. Every channel value is nonzero. A ratio fit determines compatible pass gains uniquely via Y₂/(1+dy), so eliminating the gains loses no information on q,b,d. If gains are independently free for every channel and pass, any allowed pair of wheels fits by assigning these gains separately. No absolute rail amplitude is recoverable in the ratio model.

**Theorem.** Suppose each axle gives three distinct phases over three passes. If their cyclic orders are opposite, the ratios determine both wheels and q for every allowed parameter triple. For the same cyclic order let L be the unique Möbius transformation taking the three x values to the paired y values. Then uniqueness for every triple holds exactly when

$$
 a=|L(0)|\ \ge\ a_* = 2ρ/(1+ρ^2).
$$

For fixed phases, define ε as the largest absolute ratio change between two allowed models divided by the smaller modulus of their two q values. The worst possible error in either complex wheel is O(ε) under opposite order or strict inequality a>a_* and O(ε^{1/3}) at equality. The latter exponent is best possible. Constants can depend on the phase schedule and ρ. These are pairwise bounds for **feasible models**. They need no lower cut on |q| because ε is relative. They give no uniform absolute signal-to-noise guarantee.

**Reduction.** A fractional linear map takes any three distinct points to any other three distinct points uniquely (map each triple to 0,1,∞ by cross ratios). It maps their generalized circles to each other. Since a holomorphic transformation preserves local orientation on the sphere, preservation of cyclic order takes disk to disk. A disk automorphism has form λ(z−u)/(1−ūz), |λ|=1, |u|<1, by composing with the inverse of the factor sending u to zero and applying Schwarz's lemma in both directions. In opposite order take 1/L first. Rotating x and y independently only rotates b and d, preserving all errors and caps. Thus write z for the rotated first phase and the second as F(z)=(z−a)/(1−az) in the preserving case or 1/F(z) in the reversing case, 0≤a<1. In the latter case a refers to |(1/L)(0)|.

Let c=(d−a)/(1−ad), k=q/(1−ad). The preserving ratio divided by 1−az is

$$
 f(z)=k(1+bz)/(1+cz).
$$

In the reversing case divide instead by z−a, obtaining f(z)=k(1+bz)/(z+c). These known dividing factors have modulus at least 1−a. The possible c form the closed disk

$$
 |c+h|\le R,\qquad h=\frac{a(1-ρ^2)}{1-a^2ρ^2},\qquad R=\frac{ρ(1-a^2)}{1-a^2ρ^2}
$$

by expanding |c+a|≤ρ|1+ac|. It lies strictly inside the unit circle. The inverse d=(c+a)/(1+ac) is Lipschitz there (subtract the fractions). The b disk is centered at zero with radius ρ.

**Uniqueness.** Cross multiplying two fits gives a polynomial of degree at most two. Three distinct samples force it to vanish identically. In the reversing case the only possible denominator root −c lies inside the unit disk and cannot cancel. The monic denominator and then the numerator are unique. In the preserving case uniqueness also follows by coprime reduction with denominator constant coefficient one, except for the constant function b=c. For that function k is fixed and any common disk point gives a solution. The rightmost point of the c disk is (ρ−a)/(1−aρ). It is strictly to the right of −ρ exactly when a<a_*, giving multiple common points because the left endpoint is ≤−ρ. Equality gives exactly one. This proves the assertion, including its endpoint. At a=0, b=d can be anything within the cap for constant ratio. At ρ=1/2, a=3/5, choose b=c equal to −1/2 or −1/3 and k=1 to get identical ratios 1−az. The gains q need not be the same.

With only two samples the equations [1,x,−ry]·(q,qb,d)=r have a nonzero complex null direction. Perturb an interior solution a sufficiently small amount along it. This keeps q nonzero and wheel sizes below the cap. Only changing q with fixed wheels could not leave r unchanged. Thus two passes cannot give a uniform guarantee.

**Stability.** Let primed quantities denote the second fit. For D_c(z) equal to 1+cz or z+c, form

$$
 P(z)=k(1+bz)D_{c'}(z)-k'(1+b'z)D_c(z).
$$

The values of P at the three samples are bounded by 4ε min(|q|,|q'|)/(1−a). Invert the fixed Vandermonde matrix to bound each coefficient by a schedule-dependent constant times ε min(|k|,|k'|). Evaluation at any point of the closed unit disk, also for the reversed polynomial z²P(1/z), keeps this type of bound.

For preserved order evaluate the reversed polynomial at −b', −b, −c and −c'. Taking absolute values yields

$$
 \max(|b-b'|,|c-c'|)\ \max(|b-c|,|b'-c'|)\le C ε.
$$

For example at −b' only k(b−b')(c'−b') survives and at −c only k(b−c)(c'−c) survives. The four products bounded this way are

$$
 |b-b'|\cdot |b'-c'|,\quad |b-b'|\cdot|b-c|,
 \quad |c-c'|\cdot |b-c|,\quad |c-c'|\cdot |b'-c'|.
$$

For a>a_* the disk gap is positive, giving the Lipschitz claim. At equality let p=−ρ be the contact point. Expanding the disk conditions about p gives

$$
 |b-c|\ \ge\ \Re(b-c)\ \ge\ |b-p|^2/(2ρ)+|c-p|^2/(2R).
$$

The same holds for primes. If M=max(|b−b'|,|c−c'|), some distance to p is ≥M/2, so M³≤8 max(ρ,R) C ε. For reversed order, the reversed polynomial evaluated at −b' and the original evaluated at −c give the factors |b−b'||1−b'c'| and |c−c'||1−bc| respectively. The factors involving products are ≥1−ρ. This establishes all upper bounds and covers zero coefficients.

**Sharpness.** At equality choose k=k'=1. For sufficiently small positive t take

$$
 b_\pm=p+Ct^2\pm it,\qquad c_\pm=p-Ct^2\pm it,
 \qquad C>\max(1/(2ρ),1/(2R)).
$$

The two disk conditions hold since 1+C²t² is then less than both 2ρC and 2RC. The two b values differ by 2t, while f equals 1+2Ct²z/(1+c z). Subtraction gives output gaps proportional to t³ at each phase, with denominators bounded away from zero and gains tending to nonzero limits. No larger uniform exponent can hold. This example concerns **complex** wheel recovery. Its two b magnitudes are equal. It gives no corresponding impossibility for binary amplitude screening. At tangency the constant reduced function also admits infinitely many algebraic fits without disk restrictions, so an unconstrained linear inverse can be singular despite constrained uniqueness.

## Error accounting for the simulated screen

For u measured in rail wavelengths on [−10,10], the real signal is twice the real part of H(exp(2πiu)+w z exp(2πi(1+γ)u)). Its normalized integral against exp(−2πiu) is

$$
 H(1+w z\,\mathrm{sinc}(20γ)) + \overline{H w z}\,\mathrm{sinc}(20(2+γ)),
 \quad \mathrm{sinc}(v)=\sin(πv)/(πv).
$$

The conjugate rail term integrates to zero. Bound total complex error against the first term by σ=0.0005+1.69ρ|sinc(20(2+γ))|. Effective phases have modulus at most one and differ from their observed encoder versions by ≤η=.001, since chord length never exceeds arc length. This treats γ as known. The circle theorem is exact at γ=0 only.

For measured coefficients U,V and ratio r=U/V, the first-term ratio differs by at most e=(σ₁+|r|σ₂)/(|V|−σ₂) via subtraction. The denominator is safe throughout this challenge because the ideal second-channel magnitude is ≥.7(1−ρ) and the error bound is below .002. Thus |q|≤Q=minⱼ(|rⱼ|+eⱼ)(1+ρ)/(1−ρ). With observed effective phases x',y', set A=[1,x',−r y']. For θ=(q,qb,d), entrywise

$$
 |Aθ-r|\le (1+ρ)e+ηρ(Q+|r|)=v.
$$

Indeed the true ratio error multiplies a denominator bounded by 1+ρ, and the phase errors multiply qb and rd. For invertible A and θ̂=A⁻¹r the component errors are at most E=|A⁻¹|v with entrywise absolute values. Wheel disk centers are θ̂₂/θ̂₁ and θ̂₃, radii (E₂+ρE₁)/|θ̂₁| and E₃ by substituting θ₂=b θ₁. A threshold label is issued only if its disk cannot cross the threshold. These are mathematical enclosures under the declared model. Floating computation is checked against truth with tolerance, without directed rounding. This is a sufficient rule and can abstain unnecessarily.

## Registered follow-up on amplitudes

Under preserved order and a=a_*, let G=max(|b−c|,|b'−c'|). The product bound gives amplitude changes ≤Cε/G when G>0. At G=0 uniqueness at the tangent point settles both amplitudes. For the first amplitude,

$$
 0\le ρ-|b|\le ρ+\Re b\le |b-c|.
$$

For the second, the identity

$$
 ρ^2-|d|^2=\frac{(1-a^2ρ^2)(R^2-|c+h|^2)}{|1+ac|^2}
$$

bounds the left side by a fixed multiple of |b−c| since R²−|c+h|²≤2R(p−Re c) with p=−ρ. Divide by ρ+|d|≥ρ. The same holds for the primed pair. Each modulus change is therefore O(min(G,ε/G)), hence O(√ε). If an amplitude threshold τ<ρ is crossed, at least one cap deficit is ≥ρ−τ, so G is bounded below by a fixed multiple of ρ−τ. In that case the crossed amplitude difference is O(ε/(ρ−τ)). This bound does not guarantee a correct label arbitrarily close to τ.

Sharpness follows by setting k=1, b=p+mt and c=p−(3−m)t for m=1,2. Both lie inside their disks for sufficiently small positive t. Each reduced ratio is 1+3tz/(1+cz), so their difference is of order t². The first amplitude difference equals t. The inverse transformation has a nonzero real derivative at p and d tends to +ρ, giving a second amplitude difference of order t. At ρ=.5, the [high precision check](magnitude.txt) passes all 14 admissibility checks and gives final ratios 2.000000, 2.000031 and 3.999982. Thus 1/2 is sharp globally, even though fixed interior threshold comparisons have a stronger margin.
