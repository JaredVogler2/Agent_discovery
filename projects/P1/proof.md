# P1 · Why one unobserved interaction changes the stability threshold

See the [model and predictions](protocol.md), [vacancy chain plan](chains.md) and [nonlinear plan](relaxation.md). All statements below concern the specified synthetic potential. Coordinates in parentheses are triangular basis indices unless stated otherwise.

## 1. What the training configurations miss

A relative position r contributes with cutoff w(|r|²). Define q=Σwr, p=Σw|r|²r and χ=det(q,p). The determinant is an oriented **Cartesian** area. Reflections negate χ. Both χ² and χ⁴ are invariant under all orthogonal transformations, translations and permutations of like particles. The quintic cutoff is C², and all terms are polynomial on an open neighborhood of the reference configurations.

Under a common linear deformation F with singular values in [0.95,1.05], all nearest-neighbor distances are at most 1.05 and all more distant sites are at least 0.95√3 away. Thus every cutoff is constant on an open neighborhood. In a perfect lattice opposite bonds cancel in q and p. Both χ and its differential vanish there. Hence varying γ changes neither energy nor first nor second derivatives at any such bulk deformation. The same argument gives identical harmonic operators on arbitrary wavelengths in the infinite crystal. With one missing neighbor of deformed vector r, the moments become −r and −|r|²r. They are collinear. This proves equality of energies and forces for the unrelaxed strained defects whenever no site lacks two neighbors. It does not imply those forces vanish at general strain.

## 2. A factorization on the vacancy shell

At identity each surviving nearest-neighbor bond has unit length. The reference forces vanish. Let S map a displacement u to the vector of extensions r·(uⱼ−uᵢ) on undirected bonds i,j with r from i to j. The pair energy has quadratic part ‖Su‖²/2. Write H=SᵀS. For the configurations here the surviving elementary triangles form a connected sheet with disjoint interior hexagons removed. The six neighbors around each hole remain, and every surviving bond is on at least one triangle. Indeed losing both incident triangles would require two removed vertices at graph distance two. The hexagonal holes do not touch for the tested separations. Connections between triangle interiors can be chosen to avoid vertices and cross surviving edges. Each zero-extension field restricts on a triangle to an infinitesimal rigid motion. Neighbors sharing an edge must agree on that motion. Periodicity excludes rotations, leaving exactly two translations.

Let n be the outward unit direction from a hole to a nearest surviving site i. At this site q=p=n. For the counterclockwise 90° rotation J, the derivative is

    dχᵢ(u) = det(n,dp−dq) = 2 Σ det(n,r) r·(uⱼ−uᵢ).

If zᵢ is supported at i with value −2Jn, its bond extensions there are 2 det(n,r), independent of the chosen edge orientation. Therefore dχᵢ(u)=zᵢᵀHu. All remaining sites have zero differential. Collect these columns in Z. The perturbed Hessian and the smaller matrix that determines its inertia are

    Hγ = H − γHZZᵀH,       C = ZᵀHZ.

On the complement of translations put y=H^(1/2)u. The quadratic form in y has matrix I−γWWᵀ with W=H^(1/2)Z. The nonzero eigenvalues of WWᵀ and C coincide. For γ>0 each λ of C with γλ>1 contributes one negative direction, and each equality an additional zero mode. If Ca=λa then HγZa=(1−γλ)HZa. Since ZᵀZ=4I, the Rayleigh quotient of Za is λ(1−γλ)/4. This need not be an eigenvalue away from the zero crossing.

One ring gives diagonal entries 12 from four nonradial bonds of squared extension 3 each. Adjacent ring sites share one bond with opposite extension signs, giving −3. Other entries vanish. The cyclic eigenvalues 12−6 cos(2πj/6) are 6,9,9,15,15,18. The first crossing at γ=1/18 has the alternating tangent mode, supported exactly at the six neighbors, with no dependence on the supercell size N≥6.

## 3. Localization after the crossing

The registered [finite-cell tests](localization.csv) check eigenvalues and mass directly. The following analytical explanation goes beyond the numerical convergence criterion.

On the infinite punctured lattice, H is bounded and nonnegative with norm at most 12, by summing squared bond displacement differences and using degree at most six. A compact trial vector of quotient −9/16 at γ=1/16 forces a negative spectral value. The perturbation has finite rank. The nonnegative operator has no negative essential spectrum, so the negative spectrum consists of isolated eigenvalues. The same factorization as above, applied to y=H^(1/2)u without requiring an inverse, bounds the dimension of a negative subspace by one. Thus exactly one negative eigenvalue exists.

Write this eigenvalue as −b, b≥9/16. For a normalized eigenvector u,

    u = (H+bI)⁻¹ γHZZᵀHu.

The source on the right is supported within graph distance two. The inverse is the convergent series in powers of (12I−H)/(12+b) divided by 12+b. Each power increases the possible support by at most one shell. This gives an exponentially small tail in norm, uniformly also for the periodic cells, since the source norms are bounded and 12/(12+b)≤12/(12+9/16)<1. In particular, any sequence of growing cells has a subsequence converging locally, with no loss of norm, to an infinite-lattice eigenpair. Uniqueness fixes the limit up to sign.

At nonzero negative eigenvalue the infinite-lattice vector cannot be compact. Let w=u−γZZᵀHu, so Hw=−bu and w=u outside the first ring. If the largest first basis index with nonzero u were m≥1, the equations in the next column m+1 would have zero right side. Their only possible nonzero terms come from the two adjacent sites in column m, along two independent bond directions. Both projections must vanish separately. Each site in column m is tested along both directions by successive equations, so w vanishes on that column. This rules out m>1. Apply the argument in the six rotated coordinate systems. The remaining support of u lies on the first ring, where the same outer equations force w=0. Then Hw=−bu implies u=0, a contradiction.

## 4. Multiple disjoint shells

Now delete consecutive sites spaced by one of the four vectors in [chains.md](chains.md). The N values there avoid any additional contact across the periodic boundary. Every diagonal six-by-six block is the same as before. The only possible cross term is from a bond joining two ring sites. For graph distance at least four there are none. For spacing (3,0) the single connecting bond is radial and has zero extension for both tangents.

For spacing (2,1), the shortest paths have steps consisting of two copies of (1,0) and one of (0,1). If two successive steps coincide, the middle bond is radial at one end. The remaining path has middle step (0,1) between ring directions indexed 0 and 3 on successive holes. Their two tangent extensions on that bond have the same sign and product 3. This gives one cross entry +3 and its transpose.

For two such holes, rotate the second ring's numbering by three. The upper spectral branch is the one-ring matrix plus 3e₀e₀ᵀ, by symmetric and antisymmetric splitting. The spectral weight of e₀ in each discrete Fourier vector is 1/6. Hence the largest root s>18 satisfies

    1 = (1/(s−6) + 2/(s−9) + 2/(s−15) + 1/(s−18))/2.

The right side is strictly decreasing and crosses one between 18.5 and 19. The [independent elimination](review.md) gives the exact first unstable lengths at both inverse parameters, including the triple at 19.

For an open chain of k rings, multiply coordinate j of ring i by (−1)^(i+j). All off-diagonal nonzero entries become +3. The largest eigenvalue increases strictly with each appended ring by positivity of the leading eigenvector of this connected nonnegative matrix. Give every transformed ring the test vector (√2,1,1,√2,1,1). With both end links present each component ratio of matrix product to vector is 15+3√2. Missing end links strictly reduce the largest eigenvalue for any finite k, as seen by taking the scalar product with the positive leading eigenvector. The test vector's Rayleigh quotient loses 12/(8k) because one undirected link of weight 3 between two √2 entries is missing. Thus the largest eigenvalue sₖ obeys

    15+3√2−1.5/k ≤ sₖ < 15+3√2.

The limit describes this family of open chains, without making a packing optimum claim.

## 5. Nonlinear stability exactly at the isolated threshold

The [independent straight-path calculation](review.md) alone leaves open whether other displacements lower the fourth-order term. Work at γ=1/18 in a fixed periodic cell N≥6, projecting off translations. The Hessian is strictly positive off its one-dimensional kernel. Let v be the alternating tangential kernel vector with squared norm two, using the normalization in [local.py](local.py). Write a displacement as tv+y with y orthogonal to v and translations. Local analyticity and the implicit function theorem give a unique minimizing branch y(t) near zero, since the Hessian on this complement is positive definite. Its first derivative is zero by the kernel identity, so y(t)=t²w+O(t³).

The coefficient of t⁴ along this branch is the minimum of the coefficient along tv+t²w. Indeed the latter is a constant plus a linear functional from the cubic and the quadratic form wᵀHγw/2. The branch stationarity equation at order t² is exactly the minimization condition. The pure cubic vanishes since rotation by π/3 sends v to −v. Every dihedral symmetry maps v to ±v and preserves the fourth coefficient as a function of the transformed w. By convexity, averaging w over those symmetries cannot raise the coefficient.

The averaged displacement is parallel to the lattice position at every site within two shells. Each such site has a stabilizing mirror. The three orbits have radii 1, √3 and 2. Write their displacements as a, b, c times the respective position vectors. The moment differential of any invariant w vanishes at every site. Away from the ring it is already zero, and at each ring site its stabilizing mirror reverses the determinant. Thus the quadratic contribution from w uses only the nonnegative bond energy. The part linear in w can involve only sites within the two shells. For pair terms this follows from the support of v. For the moment terms a cubic contribution must contain a first derivative of χ, supported only on the ring, and all its arguments are then within one more step. A pure fourth term can also involve second-shell centers, whose full neighbors must be included when computing the reference moments.

Discard only the nonnegative quadratic bonds of w leaving or outside the patch. [Exact expansion](relaxation.py) gives the following lower bound on the fourth coefficient, with z=(a,b,c):

    2153/2 − a − 15b + 4c + zᵀ M z/2,
    M = [[15, −9, −12], [−9, 27, 0], [−12, 0, 36]].

The leading principal minors are 15,324,7776. The minimum at (7/12,3/4,1/12) is 4283/4>0. The trial field extending these patch values by zero instead adds 27b²/2+18c², giving 34511/32. It only checks the expansion and need not be the best relaxed trial. The straight path itself gives the tighter upper bound 2153/2. Positivity of the lower bound proves a strict local minimum modulo translations even at the critical parameter. This argument gives no cell-independent radius of that neighborhood or claim of global stability.

A [separate argument](uniform.md) proves a uniform neighborhood by reserving transverse energy before minimizing the quartic expression.
