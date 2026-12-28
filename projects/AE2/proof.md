# Coupled periodic ribbons and inverse signatures

## Contact criterion

Use the [AA4 geometry](../AA4/proof.md) with constant projected widths, unit pitch, vertical thickness t and continuous center height bounded by ±t/2 with Lipschitz constant S. Every ribbon passes both over and under. Contact is permitted. For shear departure γ from orthogonality put c=cos γ, s=sin γ and β=1−t/S. Same-family strips require c≥u for every adjacent pair of mean width u. Otherwise their interiors overlap in a longitudinal band where one center height ranges between both extremes. Continuity forces equality of the two centers somewhere within the band.

At an opposite-family crossing the height constraints force both centers onto their assigned extreme heights throughout the footprint overlap. For traveling width w and crossed width b the overlap projects onto a plateau of half-length (b+sw)/(2c) along the traveler. This follows by projecting the four corners defined by |v|≤w/2 and |−cz+sv|≤b/2 along coordinate z. Between two crossings at which the sign changes, with crossed mean width u, the remaining distance must be at least t/S. Thus βc≥u+ws at every switch. These inequalities suffice by keeping same-sign runs constant and using linear ramps between consecutive opposite plateaus. Both plateau ends advance along the traveler under parallel packing. The switch angle is

    γ(w,u) = arccos(u/sqrt(β²+w²)) − arctan(w/β).

No angular energy is assumed to prohibit a feasible height. The [separate LP](contact.py) takes all projected corner extrema modulo each period, imposes plateau contacts at every covered endpoint, and bounds changes between successive sorted endpoints including wraparound. Piecewise interpolation recovers feasible heights from feasible samples.

## Entire cyclic histories

A history is a cyclic word of pairs (traveling sign, crossed width), marked jointly, preserving direction. At fixed layout, the sum of own widths per history and family determines every response that sums own width times a common functional of the history and strain. It is also necessary for equality under *all* such laws by using indicator functionals. Choosing indicators multiplied by strain suffices if observing derivatives only. Any exactly minimized, width-scaled internal energy with independent variables per ribbon and cyclic shift symmetry belongs to the class. This includes nonlocal interactions along that ribbon.

Let r=p/q>1 be reduced with ra<β. Take two identical row-width blocks of length d=p+q. In each, positions 0,2,…,2(q−1) have width ra and the others width a. These broad rows are nonadjacent including across block ends. Column widths are (ra,ra,a,a). Write y as d pluses followed by d minuses, and x=y on narrow rows, x=−y on broad rows. Signs are from the row perspective. Use columns

    A = [x, y, −x, −y]       B = [x, −y, −x, y].

Rows and columns are balanced. In the column family, y and −y are related by a shift d preserving crossed widths. Reversing all signs to use the column perspective preserves this fact. In the row family put U=(+, +, −, −) and V=(+, −, −, +). In A the narrow rows give U and −U, each p times. The broad rows give V and −V, each q times. In B these assignments exchange. Each signed word carries identical total traveling width pa=qra. Thus all signed cyclic histories match.

A has a broad traveler switching across an adjacent broad pair. Its limit solves βc=ra(1+s). At that angle c>ra, so all packing bounds have strict slack. B lacks this type because broad row signs at the two broad columns agree and no two broad rows are adjacent. All remaining switch types have strict slack since the angle is positive. Hence B has strictly greater geometric range.

Conversely at irrational r equality of the traveling-weight totals fixes the integer narrow and broad counts separately for each history. All switch types and the packing thresholds are then identical. This concerns fixed widths, sequences and ratio within a comparison.

## Minimum row count under signed-history matching

Suppose the crossed column-width cycle has exactly one broad-broad edge. It is distinguished in every signed marked row history, including its direction. Suppose A has broad rows switching there while B has none. For each switch direction let h be the number of such broad rows in A. The extra number of narrow rows of this direction in B must equal ph/q. Thus h is divisible by q. Across two balanced columns the two switch directions have equal unweighted counts in each cell. Subtracting these equalities between cells shows that (p/q−1)h is the same in both directions. Hence h≥q in each. A needs ≥2q broad rows and B needs ≥2p narrow rows. The layout is the same, giving the sharp bound 2(p+q). Reversal quotients, several broad pairs and particular energy laws do not automatically inherit this argument.

## Periodic minimization

For a traveling ribbon of n links let g_i=1 minus the mean of the two crossed widths, and d_i=t times the difference of adjacent 0/1 signs in its own over convention. At zero shear extend its pitch to 1+e without transverse movement. Define z_i=g_i+e>0, ℓ_i=√(z_i²+d_i²), α_i=atan(d_i/z_i). Each crossing plateau carries an internal rotation θ_i, independent of centerline tangent. In dimensionless units the energy per unit traveling width is

    Σ (ℓ_i−ℓ_i(0))²/(2ℓ_i(0))
      + min_θ ½ Σ [(θ_i−α_i)²+(θ_{i+1}−α_i)²+κ(θ_{i+1}−θ_i)²].

Write Pα for the cyclic predecessor shift and B=I+P. The θ normal matrix H=2I+κ(2I−P−Pᵀ) has eigenvalues 2+κ(2−2cos(2πj/n))≥2. Thus θ=H⁻¹Bα is unique. The minimum rotation energy is αᵀMα with M=I−BᵀH⁻¹B/2. For κ=0 it equals Σ(α_i−α_{i−1})²/4. For the axial derivative, the stationary θ contributes no chain-rule term. Differentiate each length using z_i/ℓ_i and multiply each α derivative −d_i/ℓ_i² by 2α_i−θ_i−θ_{i+1}. Report the derivative with respect to strain, with no removal of preload.

## Inverse theorem for a single fixed finite κ≥0

Fix a family and layout. Combine identical g values. Let A_g=atan(t/(g+e)), and put Z_ig=d_i/t on links of class g and zero elsewhere, so α=ZA. Summing by ribbon with weights w, let C=Σ w ZᵀMZ and T_g be the weighted switch count for gap g. Let H_g count the total link weight in that class, fixed by the layout. With z=g+e define

    L_g=√(g²+t²),    E_g=(z²+t²)/(2L_g)+L_g/2−√(z²+t²).

Then the family energy is exactly

    Σ_g [H_g e²/(2g) + T_g (E_g−e²/(2g))] + Aᵀ C A.

Indeed each non-switch has length z and its own energy e²/(2g). Thus equal T and C imply equal forces. We now prove necessity.

If forces agree on an open interval, the energy difference is a constant analytic germ there. Continue the identity on paths avoiding the finitely many points −g±it. The roots and logarithms defining the germ admit continuation on these paths. Locally A_g=(log(z+it)−log(z−it))/(2i) on branches matching its real value. A counterclockwise loop about −g+it alone changes A_g by −π and flips just that square root. Two turns restore all roots and translate one coordinate of A by −2π. Iterated double turns about each distinct upper point therefore preserve the identity at the basepoint on the entire translated integer lattice A+2πℤᵏ.

The only varying term there is the quadratic in A. Its difference must be constant on that lattice. A polynomial constant there is constant everywhere by iterating the one-variable result. Thus the symmetric matrix difference is zero, including cross terms. A single loop about each upper point now changes only −ΔT_g √(z²+t²), forcing ΔT_g=0 since the root is nonzero at the basepoint. This argument works at κ=0, for repeated gaps after coalescence, and for each independently observed family. It presupposes exact functions, known geometry and a fixed director law.

For irrational width ratio, unique decomposition T_g/a=N_g+rB_g with integer counts determines all switch types per family. This proves equal limits even for the one specific model. Fixed-layout equality of arbitrary signed histories is unnecessary for this consequence.

## Exact check over the coupling continuum in the finite census

For the six-by-four census, a link belongs to one of three possible gap classes, indexed by the number of broad crossed widths. Compute M and the summed symmetric C in rational arithmetic up to a known common integer scaling. In a Fourier mode of the n-cycle with λ=2−2cos(2πj/n), M acts by 1−(4−λ)/(2(2+κλ)). The zero mode contributes zero. The alternating mode contributes one, independent of κ. The remaining λ are 2 for n=4 and 1,3 for n=6. Thus multiplying by 1+κ or (2+κ)(2+3κ), respectively, makes every entry a polynomial of degree ≤1 or ≤2. These factors are positive throughout κ≥0. Exact samples at 0,1,2 suffice and the extra evaluation at 3 checks the reconstruction.

[reduced.py](reduced.py) inverts each small H by fractions and verifies the integer inverse product. It groups by both families simultaneously. Global sign changes negate α. Reversal reverses the marked links and negates the oriented differences. Both preserve T and the quadratic form since M is symmetric circulant with reflection symmetry. Therefore the histogram quotient by arbitrary individual complement and reversal refines the all-coupling classification. Their equal cardinalities in the census prove equality of these partitions there.

[positive.py](positive.py) compares every distinct pair of all-coupling classes within a common T group and layout. For simultaneous nonzero scalar polynomial differences, eliminate the quadratic term between two nonproportional entries. A nonzero constant means no candidate. A linear remainder gives a rational candidate checked in every entry. If the polynomials are proportional use the discriminant and integer sign comparisons for both roots, including repeated roots and irrational ones. Identically zero coordinates are skipped. Unit cases cover mixed zero and positive roots, irreducible quadratics, repeated roots and empty intersections. Integer matrix arithmetic is safe for this census. Each numerator kernel entry has absolute value below 10,000, link counts ≤6, integer own-width sums ≤12, and the common denominator multipliers are below 10⁶ before multiplication by factors ≤55. Interpolation and checking at 3 remain below signed 64-bit limits. Root arithmetic uses Python integers and rational numbers. This enumeration says nothing about other repeats or layouts.
