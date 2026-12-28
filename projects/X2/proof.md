# Identifiability by paired-line intersections

## Geometry and symmetries

Let Rz and Rx be active right-handed rotations about the indicated axes. In Earth-fixed equatorial axes the ray to the sun at physical time t is

$$
 s(t)=R_z(-a-Ωt)R_x(ε)(\cos L(t),\sin L(t),0)^T.
$$

The constant a fixes the local meridian. L is known given physical time. Recorded times omit a common offset τ. The dial uses orthonormal coordinates with a marked origin. Its proper rotation A maps ray components into dial coordinates. For a tip (p,q,h) above the plane (h>0), intersect the line from the tip away from the sun with the plane. When (As)₃>0 the observed homogeneous shadow coordinate is proportional to Hs, where

$$
 H=K A,\qquad K=\begin{pmatrix}-h&0&p\\0&-h&q\\0&0&1\end{pmatrix}.
$$

If the orbital longitude is held fixed at each reading while the clock changes by δ, replacing A by A Rz(Ωδ) leaves all shadows unchanged. No number of such readings resolves this symmetry. Daylight can bound the allowed shift. A known plumb vector in dial coordinates breaks this particular symmetry away from the poles, up to complete turns. An independently timed anchor at a nonpolar ray also changes under this compensation unless Ωδ is a full turn. These statements alone do not rule out other fits.

Take times tⱼ=−φ/Ω, 0, +φ/Ω and repeat each after M full **sidereal** rotations. M is a positive integer. The two rays with the same j lie on a projective line, the image of the ecliptic plane under a fixed rotation for that pair. Their common rotation about the polar axis depends on τ, but the relative phases θⱼ are +φ,0,−φ. On each line use the ecliptic angle λ as homogeneous coordinate (cos λ,sin λ). For two lines j,k the angle of their intersection on j is

$$
 u_{jk}=π/2+f(θ_k-θ_j)\pmod π,\qquad
 f(d)=\arctan(\cos ε\tan(d/2)).
$$

Indeed taking the dot product with the other plane normal and dividing by sin ε gives sin d cos λ + cos ε(1−cos d) sin λ=0. This requires sin ε≠0. When 0<φ<π/2 and cos ε>0 the two intersection angles on a line differ modulo π because f increases strictly on (−π,π) and takes values in (−π/2,π/2). These are intersections of **lines through paired points**, even when the intersections themselves occur at infinity.

## Eliminating the dial

For line j denote the two intersections by U,V with angles u,v, and the two samples by X,Y, also writing X,Y for their ecliptic angles. Use the same ordering of other lines on the image and the sky. Form

$$
 N=[U,X][V,Y],\quad D=[V,X][U,Y],\quad
 Q=\sin(u-v)\frac{N+D}{N-D}.
$$

Here brackets are determinants in any two homogeneous coordinates spanning that line. Basis changes and rescaling individual points multiply N and D by the same nonzero factor. The ratio therefore survives any unknown nonsingular homography, even when one bracket vanishes. In the ecliptic coordinates, substituting sines of angular differences gives

$$
 Q=\frac{\cos(X+Y-u-v)-\cos(Y-X)\cos(u-v)}{\sin(Y-X)}.
$$

In those coordinates N−D=sin(v−u) sin(Y−X), which cannot vanish if the paired samples are distinct projectively. If M=0 or the paired longitude difference is a multiple of π, that pair cannot supply its line. Exact duplicated samples on a single date add no projective data. If ε=0 and L evolves uniformly, all planes coincide and a clock shift is again a single rotation with speed Ω−n.

## Circular uniqueness

Assume L(t)=L₀+nt, 0<n/Ω<.01, .9<cos ε<1 and the paired difference Δ=2πMn/Ω is not a multiple of π. The invariant Q determines

$$
 \cos(g_j+2nτ)=Q\sin Δ+\cos Δ\cos(u-v),
 \qquad g_j=2(L_0+nt_j)+Δ-u-v.
$$

Two such equations are linear in cos(2nτ), sin(2nτ). Between the center and later line the phase difference is 2(n/Ω)φ−f(φ)−f(2φ). It lies strictly between −π and zero. Indeed f(d)≥cos ε·d/2 for d∈[0,π) by concavity of arctan on the positive half-line, and f(d)≤d/2. Thus the two equations are independent. This recovers τ modulo half the orbital period without metric calibration.

Conversely adding kπ/n to τ changes all rays by (−1)^k Rz(−Ωkπ/n). A homography absorbs this transformation, so these are exactly the projectively equivalent clocks. For pose recovery assume no sampled point is a vertex. The four points from two pairs form a projective frame since any three include one complete pair and a point off its line. Their ray-to-image map determines H up to scale. Choose the sign giving positive determinant and normalize the bottom row to unit norm. Its dot products with rows one and two give p,q. The norm of the first row after subtracting p times the last gives h. Then A=K⁻¹H is unique. In particular, odd k reverse all incidences in the compensated metric pose and are physically disallowed. Even k give equivalent poses by polar compensation subject to visibility. On |τ|≤1 hour the stated orbital period >4 hours leaves only one projective solution. These conclusions require calibrated metric dial coordinates for the metric parameters. If coordinates are known only projectively, the clock argument still holds.

## Eccentric extension

Use the [registered extension](eccentric-plan.md) with the panel's Ω,n,ε and any pericenter. Let e≤.017, 1≤M≤28, π/12≤φ≤π/4, and angles unwrapped. Kepler motion with true anomaly f₀ gives

$$
 L'=n(1+e\cos f_0)^2/(1-e^2)^{3/2},
 \qquad .96n<L'<1.04n,\qquad
 |dL'/dL|<.035n.
$$

For each pair write Δ=Y−X, S=X+Y−u−v. Then 0<Δ<.51, Δ/sin Δ<1.05, and |Δ'|≤.035nΔ, with prime here denoting change per second of clock offset. Differentiation yields

$$
 Q'\sin Δ=-(X'+Y')\sin S+
 (Y'-X')\frac{\cos(u-v)-\cos S\cos Δ}{\sin Δ}.
$$

The second term is bounded in magnitude by .0735n. For the first term, at nominal τ=0 the difference between the two S values has magnitude at least 1.35φ−2·1.04(n/Ω)φ>.35 radians and at most 1.5φ<π/2. This follows from the same intersection-angle bounds as before, with X,Y each advancing by at most 1.04(n/Ω)φ between the center and later observations. The larger |sin S| is therefore at least sin(.35/2), by distance to integer multiples of π. Choose that line once. Its S changes by at most 2.08n·3600<.0015 over the clock interval. Consequently |sin S|>.17 throughout. Its derivative Q' has constant sign and magnitude above (.17·1.92−.0735)n/sin Δ > .15n/sin Δ. This proves uniqueness on the full interval. It does not provide a noise bound on Q computed from short image segments.
