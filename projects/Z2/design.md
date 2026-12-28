# A sharp three-phase design within counterrotation

This [follow-up](design-plan.md) was motivated by the initial simulated performance. Assume exact phases, no slip, and yⱼ=1/xⱼ for three distinct unit xⱼ. The ratio is rⱼ=q xⱼ(1+b xⱼ)/(xⱼ+d). Consider the absolute determinant of the matrix with rows (1,xⱼ,−rⱼ yⱼ) divided by |q|. Its minimum over |b|,|d|≤ρ is maximized by equally spaced xⱼ, uniquely up to rotation and permutation. The optimum is

    3√3 (1−ρ²)/(1+ρ³).

**Proof.** Multiply each row by xⱼ+d. The columns become the evaluations of x+d, x²+dx and −q(1+bx). Taking the determinant of their coefficients in the basis (1,x,x²) gives magnitude |q| |1−bd|. The normalized volume is therefore

    |V(x)| |1−bd| / |∏(xⱼ+d)|,

where V is the Vandermonde determinant. Each Vandermonde column has norm √3. Hadamard's inequality gives |V|≤3√3, with equality requiring ∑xⱼ=0, which forces an equilateral triangle.

For an arbitrary schedule take the three roots of d³=ρ³∏xⱼ and set b equal to the conjugate of d. The numerator factor is 1−ρ². Averaging the complex denominator product over these d cancels the linear and quadratic terms, leaving (1+ρ³)∏xⱼ. Thus at least one denominator magnitude reaches 1+ρ³. This proves the upper bound on the worst volume. For equally spaced xⱼ the product is exactly ∏xⱼ+d³. Its magnitude never exceeds 1+ρ³, and |1−bd|≥1−ρ². This proves attainment.

The [direct test](design.py) evaluated all 220 phase triples on twelve equally spaced nodes. For each of four caps the [output](design.txt) reports the cap, 660 determinant comparisons, target volume and four tied equilateral triples. Other schedules, alternative normalizations, worst singular values and label accuracy require separate analysis.
