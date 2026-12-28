# Independent argument from the registration

The lead used the [registered conjecture](protocol.md) before reading the investigator's proof or enumeration. This is a second derivation prompted by the conjecture.

Let F be the corrected log population and L its endpoint chord. Log-sum-exp is convex and strictly decreasing for a finite positive mixture at finite temperatures. Set D=max(L−F) on the observed energies. The approximant L−D/2 has negative slope and residual F−(L−D/2) equal to D/2 on the endpoints and −D/2 at a deepest interior level M. No affine change improves this, since a positive change at both ends cannot be negative at M. For D=0 equality is automatic.

To improve strictly with screens, the change in the approximant, including the screen difference, must be of the form g(E)+s(λ), positive on every endpoint observation and negative on every M observation. Pick an endpoint A with g(A)≤g(M), possible because g is affine. Then every s at A strictly exceeds every s at M. A four-letter alternation of A and M would force two changes of direction. This proves sufficiency even when several gaps tie.

Conversely suppose A and M lack such an alternation. Choose affine g with g(M)=0 and g(A)=−1/2. At the opposite endpoint B, g(B)>0. Take 0<η<g(B). On the restricted wavelength sequence there are at most three runs. Give s value +1 at A and −η at M and interpolate between, extending flat at either end. This has at most one turn. It can be written as a difference of two decreasing nonnegative functions by adding the same sufficiently steep descending baseline to s and to zero on the bounded wavelength interval. Thus g+s has every required strict sign regardless of the position of observations of B.

To isolate M as the unique deepest gap, take F_k(E)=log(exp(−2k(E−M))+exp(−k(E−M))). Dividing by k gives uniform convergence to the larger of the two affine functions, with error at most log(2)/k. Its chord gap is a tent uniquely maximized at M. Hence the gap of F_k has that same unique maximizer for sufficiently large finite k on a finite set of energy levels. All inactive levels have strict slack. A small positive multiple of g+s improves the maximum residual while preserving negative slope. This proves necessity only in the broad pairwise screen model. The interpolated correction need not come from a difference of two power laws.

## Panel enumeration

The [second enumeration](independent.py) uses the same extracted transition table as the investigator. With exactly two wavelengths per level, alternation is equivalent to exactly one endpoint wavelength falling strictly inside the interval spanned by the middle level. The [output](independent.txt) lists temperatures, optical depth, upper wavelength, flux floor, panel count, protected count and best protected distance, with line IDs at the primary band and cut. Under the main conditions only five of 35 panels satisfy the order condition. Their largest distance is about 0.0211, below 0.10. Extending the band to 4.8 μm with the same floor gives a best distance of 0.2914. This is a synthetic comparison given the excitation model and line constants.

## Order and deletion follow-up

The [independent run count](edge.py) expands the same line table into panels with two or three lines per level and deletes each line in turn. Each restricted endpoint/interior sequence must have at least r+3 runs when r turns are allowed. Indeed, strict separation of the two labels would force two adjacent slopes of opposite signs at every internal point of an alternating subsequence. Conversely if there are at most r+2 runs, the interpolation construction above has at most r turns. The proof is for the stated broad screen model.

At R=1000 with the primary source and a 1% floor, the [simple calculation](edge.txt) without uncertainty padding reproduces the padded selected-line counts 240, 48 and zero, respectively for one turn, two turns and one turn after any deletion. At the 0.1% floor the corresponding counts are 1,241, 185 and two. The strict isolation screen against additional transitions was calculated separately by the investigator.
