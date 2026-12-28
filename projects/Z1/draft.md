# Separating sheet and scanner distortion on a finite observation window

## Abstract

Two scans related by a known quarter-turn identify relative affine distortion up to a similarity. Nonlinear ambiguity remains, even with additional commensurate shifts. In a dense correspondence model on a finite square we show that adding known shifts of lengths 1 and √2 in one direction removes the exact ambiguity on an interior square. With consistency error ε and a common Lipschitz bound on the derivative of the relative deformation, the worst displacement scales as ε^(2/3) and the worst directional strain contrast as ε^(1/3). Without the derivative regularity the displacement rate degrades to ε^(1/2), and strain contrast need not diminish at all. These are mathematical bounds on relative factorizations. No historical sheet was examined.

## Why relative coordinates?

[Geometric correction of scanned maps](https://doi.org/10.2208/jscej.2004.27), [two-dimensional stage self-calibration](https://doi.org/10.1016/S0141-6359%2897%2900005-6) and [lattice error analysis](https://doi.org/10.1117/12.275956) are established topics. We ask how far two candidate distortions could differ when all view changes are known only through their consistency with the candidates. The [search record](sources.md) describes the limits of the prior-art comparison.

Let a sheet map P take reference marks to coordinates x, and let S be the scanner map. A view with placement T observes S(Tx). The alternative sheet and scanner maps F∘P and S∘F⁻¹ give exactly the same reference image. For invertible S their other views agree exactly wherever F(Tx)=T(F(x)). We [registered](protocol.md) the following deterministic approximate version.

- The window is B=[−3,3]² and the core C=[−1,1]². Require ‖F(Tx)−T(F(x))‖≤ε at every x with x and Tx in B. Placement parameters and a common origin are known exactly.
- Write F=I+f, with f globally continuously differentiable, operator norm ‖Df‖≤1/2 and Df Lipschitz with constant one. All vector norms are Euclidean. The bound on Df makes F invertible since x↦y−f(x) is a contraction for each y. F⁻¹ has Lipschitz constant at most two.
- Report M=sup on C of ‖f‖ and A=sup on C of |∂₁f₁−∂₂f₂|. A measures a linearized axial strain difference. The consistency error is in latent coordinates. For identity S the raw view disagreement is at most 2ε. Converting an observed pixel tolerance to this assumption requires independent bounds on the maps.
- Views are the reference, R(x,y)=(−y,x) and the translations by e=(1,0) and √2 e. We also consider subsets and a replacement of √2 by 3/2.

## What survives rotation?

For affine F(x)=Lx+b, exact rotation consistency on an open set implies Rb=b, hence b=0, and LR=RL. Solving yields L=aI+cR. This is a similarity within the allowed derivative bounds. In particular the relative axial contrast vanishes. Adding a known unit translation forces Le=e and thus L=I. This affine result assumes an accurate common rotation center.

Nonlinear maps can be different. For integer q and amplitude u>0 let

    f(x,y) = u (sin(2πqx), sin(2πqy)).                    (1)

This map commutes with R in the required sense and has period one along e. Even q also gives period 3/2. Write k=2πq. The derivative norm and its Lipschitz constant are bounded by ku and k²u. With u≤1/k² both assumptions hold. Yet M=√2 u and A=2ku, attained at (1/(4q),1/(4q)) and (0,1/(2q)), respectively. The identity pair and the pair F,F⁻¹ therefore give equal views with different local strain. At q=8 every displacement and axial contrast sampled on the prescribed eighth-unit grid is zero, even though both suprema are positive.

## A bound that stays inside the window

Start (p,q)=(1,1) and repeatedly replace it by (p+2q,p+q). Then p²−2q² alternates between ±1 and p,q are coprime. Write

    N=p+q,    h=|q√2−p|=1/(p+q√2).

The shifts +√2 and −1 can be ordered to make a return by signed length h in N steps. Take the positive step at a nonpositive partial sum and the negative one otherwise, using the remaining type when one is exhausted. Every partial sum lies in [−1,√2] since unrestricted steps preserve this interval and any final same-sign tail moves monotonically to the endpoint. Reversing step signs also works. Thus starting anywhere in C keeps the walk inside B. A negative step uses the same consistency inequality in reverse.

Horizontal displacement changes along the walk by at most Nε. To move vertically rotate the two endpoints back to horizontal and use the rotation condition at each, costing only 2ε extra. Taylor's formula with unit Lipschitz derivative bounds the difference between a directional derivative and this secant by h/2. Define J as the sum of the suprema on C of the two column norms of Df. Then

    A ≤ J ≤ min(1, 2(N+1) ε/h + h).                        (2)

For displacement first note ‖f(0)‖≤ε/√2 by the quarter-turn. Each coordinate t∈[0,1] can be reached from zero to within 1/(2q)+h by at most N steps. Round t to m/q. For m=0,q use zero or one step. Otherwise choose 1≤i<q with ip≡m modulo q, and put j=(ip−m)/q. Then 0≤j<p and i√2−j differs from m/q by less than h<1/(2q). The endpoint lies in [0,1] and the same ordering argument applies. Reflect signs for negative coordinates. Walk once in each direction and correct each short remainder inside C by the corresponding column bound. Thus

    M ≤ ε/√2 + 2(N+1)ε + J(1/(2q)+h).                    (3)

One may optimize (2) and (3) over different pairs. Since N is of order q, h of order 1/q and consecutive q grow by a factor below three, choosing q comparable to ε^(−1/3) proves A=O(ε^(1/3)) and M=O(ε^(2/3)). At zero discrepancy letting q diverge forces F=I on C. The argument uses no global scanner periodicity.

## Matching examples and a regularity control

For (1), the jump at the irrational translation is at most 2u|sin πh|≤2πuh. Choose u=min(1/k²,ε/(2πh)) and q comparable to ε^(−1/3). Both terms are of order ε^(2/3), giving the matching lower orders for M and A. This argument is about worst cases over allowed f. It does not require any one fixed deformation to attain the bounds across all tolerances.

Remove only the common Lipschitz bound on Df. The bound J≤1 still holds. Equation (3) with q comparable to ε^(−1/2) then gives M=O(ε^(1/2)). For any ε>0 choose the first q≥ε^(−1/2) for ε≤1, and u=1/(2k). The jump bound is h/(2q)<1/(4q²)≤ε. This gives M of order ε^(1/2) and **A=1**, the largest possible contrast. Exact consistency still forces identity on the core by (3). Uniform strain stability for small positive errors requires more regularity than bounded first derivatives.

## Synthetic checks

The [integer path audit](paths.csv) checked all 17 prescribed pairs up to q=1,136,689. The [rational implementation](certify.py) brackets √2 by integer squares and π by alternating arctangent sums. It minimizes bounds (2)–(3) over those pairs, and maximizes conservative lower certificates from (1) using 2πh. The following values are rounded for display. [Outward bounds](bounds.csv) and [exact amplitudes](examples.csv) are provided separately.

| ε | M lower | M upper | A lower | A upper |
|---|---:|---:|---:|---:|
| 10⁻³ | 1.43×10⁻³ | 6.80×10⁻² | 6.37×10⁻² | 2.42×10⁻¹ |
| 10⁻⁶ | 1.85×10⁻⁵ | 6.31×10⁻⁴ | 4.76×10⁻³ | 2.38×10⁻² |
| 10⁻⁹ | 2.15×10⁻⁷ | 6.91×10⁻⁶ | 7.80×10⁻⁴ | 2.48×10⁻³ |
| 10⁻¹² | 1.51×10⁻⁹ | 6.13×10⁻⁸ | 5.54×10⁻⁵ | 2.26×10⁻⁴ |
| 10⁻¹⁵ | 2.13×10⁻¹¹ | 6.63×10⁻¹⁰ | 6.33×10⁻⁶ | 2.59×10⁻⁵ |

![Ambiguity bounds and missed periodic error](ambiguity.png)

*Figure 1.* Left, upper and lower certificates with dotted reference slopes for the predicted orders. Lines join tested values. Right, the commensurate control at q=8. Samples fall at zeros of the displacement.

The [coordinate checks](sample.csv) use 60-digit arithmetic to compare both latent consistency and raw transformed views for identity S. For every valid point among 2,401 grid coordinates and two analytic extremizers per example they satisfied the corresponding ε and 2ε bounds to numerical allowance 10⁻³⁶. The finite list of denominators does not reach the largest frequencies needed for the rough control at 10⁻¹⁵. The analytic conclusion A=1 there uses larger q. An [independent check](independent.txt) uses interpolation and the sine jump itself, producing compatible bounds with different constants.

## Interpretation and limitations

A reference and rotated view can remove relative affine anisotropy under the assumed placements. The examples show why a linear fit cannot validate local shrinkage. Two additional shifts control relative nonlinear ambiguity under dense correspondence, with distinct displacement and strain rates. The √2 result depends on exact shifts and on useful overlap. Finite sample spacing, uncertain pivots, placement error and changes between observations need their own error model. The proof does not establish that four views are necessary among other placement families.

Even a perfectly recovered current sheet map includes any distortion present at printing. Attribution to shrinkage would require provenance for the same physical sheet, the original metric or a justified baseline, and bounds on later deformation. No such evidence was used. The result is a mathematical design bound. A possible venue is *Precision Engineering* after deeper comparison with lattice calibration theory and independent measurement validation.
