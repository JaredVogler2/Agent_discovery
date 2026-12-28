# AD1 • A withheld order and an uncertain line-spread function

Before testing. Synthetic identifiability problem motivated by diffraction profiles. No fitted specimen data. Fourier correction, variance addition and Williamson–Hall logic are established. Seek a sharp obstruction and a shape-independent rescue with a repeated reflection family. No assertion that real instruments obey the nuisance model.

## Forward model and predictions

Use centered probability laws of finite variance on a common reciprocal-space displacement axis, no profile template. q = 1,...,5 is a normalized scattering-vector magnitude, not the angle itself. Diffraction-angle variability is specified **in this q coordinate**. D_q dilates displacements by q, * denotes convolution. Standards at q=1,5 give exact instrument kernels K₁,K₅. The two observed peaks initially are M₂ and M₃, then reveal M₄ as an additional order of family A.

    M₂ = S * K₂ * D₂(A)
    M₃ = S * K₃ * D₃(B)
    M₄ = S * K₄ * D₄(A)

S is unknown but common size broadening. A and B are the family strain laws, the target Δ = Var(B)−Var(A). All kernels are independent in the convolution model. The unknown common instrument response satisfies |Var(Kᵢ₊₁)−Var(Kᵢ)| ≤ L. Main L = 1 in synthetic squared displacement units. Do not assume known shape between standards. Check sharp witnesses also under the stronger requirement that between each neighboring pair one instrument kernel is a convolution of the other and an independent centered law of variance ≤ L.

Predictions derived from variance algebra, not tests:

1. With only the first two peaks, even the complete profiles and identical constant standards can admit both signs with arbitrarily large separation, using suitable common size nuisance in each world. Construct a non-Gaussian example. With the extra order and exact complete moments, the contrast of the q=3 variance minus the 7/12, 5/12 weighted q=2,4 variances, divided by 9, should locate Δ with worst-case absolute error ≤ L/9. Predict this radius is sharp **even using all measured profile shapes and standards**. Construct exact matching full profiles with Δ = ±L/9. Any mismatch or stronger-profile contradiction defeats that witness. Check the importance of shared size and bounded instrument variance.
2. Compare integral breadth and Fourier diagnostics on a registered synthetic panel. Predict two cases with the same standards and the same three integral breadths but opposite Δ, both guaranteed by exact moments at L = 1. Predict the support-aware low-frequency method below certifies ≥80% of all panel cases certified by exact moments, with zero wrong signs. Failure of either criterion defeats that prediction. These tests apply to exact finite profiles, without detector noise.

## Reproducible cases

Let J be the sum of four independent fair ±1/2 steps, so Var(J)=1. Write J^n for n-fold convolution, J^0 = δ₀. Let Pᵣ have masses r/18 at each of −3,+3 and remainder at zero. H has masses 2/3 at −1 and 1/3 at +2. All combinations, including ties:

* S ∈ {δ₀,J²,H}. Standards and K₂,K₄ are J². K₃ ∈ {J,J²,J³}. Choose A,B independently from {δ₀,J,J²,P₁,P₂,H,uniform on integers −2 to 2}. Keep exact rational probability vectors. Separate symmetric and asymmetric examples.
* Two-order witness. In world 0 take S = D₆(J), A = δ₀, B = J². In world 1 take S = δ₀, A = D₃(J), B = J² * D₂(J). All K are J². Compare complete profiles before revealing q = 4, then test moment and low-frequency decisions on the added order.
* Sharpness witness. S = δ₀, A = D₁/₃(J) in both. B = δ₀ with K₃ = J³ or B = D₁/₃(J²) with K₃ = J. The other four K are J².

## Diagnostics

Compute all three contrasts with the weights above. Subtracting the same standard from each cancels. Use the exact profile variances first. The integral breadth comparator uses area/max mass times the common grid pitch, width squared divided by 2π as a Gaussian variance proxy. Also search exact breadth triples for opposite certified signs independently of that proxy. No one-angle-only sign call.

Use one low frequency t=1/64 inverse displacement unit. Report log attenuation −log(|φ_M(t)/φ_standard(t)|²)/t² as a point diagnostic. For certification use the corresponding modulus statistic D=(1−|φ_M(t)|²)/t² with known observed support diameter W. By differencing two independent draws the proposed variance interval is [D,D/(1−t²W²/12)] if denominator positive, else no certificate. Apply signed interval arithmetic to the variance contrast, expanding by L/9. Verify bounds against exact variances. Use a 10⁻⁹ guard against numerical sign ties and recheck near decisions at high precision. Repeat diagnostics at t=1/32 and 1/16. Report decisions at L=2 and with a separate size variance allowed to vary by ≤1 between adjacent peaks. No claim for tails outside the recorded support. Provide unlabeled observations for an independent calculation before reporting results, and repeat the literature search.
