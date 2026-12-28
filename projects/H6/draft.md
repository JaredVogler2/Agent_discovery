# A missed hiatus can create an apparent sedimentation pulse on an intact interval

Methods draft for review · 28 December 2026 · Possible venue *Computers & Geosciences*. Authorship and priority unresolved.

## Abstract

Suppose deposition proceeds at unit rate except for a pause hidden between exact dates. Linear interpolation across the gap never estimates above-unit rates. With a common monotone cubic interpolator, each adjacent intact interval shows an apparent pulse for every resampling phase at widths shorter than that interval, under our stated endpoint convention. We derive the entire range of attainable peak scores. Instantaneous rates have sharp suprema of 4/3 for direct depth interpolation and 3 for an inverted age fit. More generally, a pause exceeding twice the normal duration of the gap forces some excess for every monotone continuously differentiable piecewise cubic depth fit without extra knots. We give a sharp minimax bound for bins wholly within intact intervals and document a failed first prediction for long bins. All evidence is analytical or synthetic.

## Model

Apparent changes in sediment accumulation have multiple causes [1]. Age modelling frameworks provide options for handling hiatuses [2,3]. We study what happens if a break is missed even though dated levels are exact. Monotone Hermite interpolation controls overshoot in the interpolated values [4,5]. That property alone does not control inferred deposition rates.

Normalize the intact interval duration and background accumulation rate to one. Dated depths are −2, −1, 0, 1, 1+g, 2+g, 3+g, 4+g with g>0. Age equals depth through 1 and depth plus H from 1+g onward. The true pause of duration H≥0 occurs at depth 1+g/2. The origin is arbitrary. The gap's secant rate is $p=g/(g+H)$. Its intact flanks each have unit duration and depth increment. Orient each flank from its outer endpoint toward the gap, reflecting both axes on the older side. Let its local age be t in [0,1].

We separate two questions. First, how do uniform grid phases change the peak inferred from SciPy PCHIP? Second, what excess is unavoidable even if all monotone cubic slopes are freely chosen? The second uses bins wholly on the flank. The first allows a bin to begin on the preceding, also intact, interval.

## A specified interpolation rule

Fit depth as a function of age directly, or fit age as a function of depth and invert monotonically. Under the [SciPy harmonic slope convention](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html), the derivative touching the gap in native coordinates is

$$
m=\frac{3(1+L)}{2L+1+(L+2)/r},
$$

where $(L,r)=(g+H,p)$ directly and $(g,1/p)$ for the age fit. Its other flank derivative is one. Put $f(v)=v^2(1-v)$ on [0,1] and zero to the left. Use native coordinate v and local depth X. In both orientations

$$
t=v-a f(v),\qquad X=t+\gamma f(v).
$$

Directly $a=0,\gamma=1-m$. For inversion $a=\gamma=m-1$. These follow by Hermite interpolation. For H>0 the direct coefficient satisfies $0<\gamma<1$, while the inverse coefficient satisfies $0<a<2$. The speed is $1+\gamma f'(v)/(1-a f'(v))$. The maximum of $f'$ is 1/3 at v=1/3. Thus the sharp suprema are 4/3 directly as H grows at fixed g, and 3 after inversion as g tends to zero at fixed positive H. At H=0 both yield unit speed. Within the gap the native derivative at fractional position z is $m+6(r-m)z(1-z)$, at most one directly and at least one for age as a function of depth. It stays positive because the harmonic slope is less than three times the smaller secant. The pulse is outside the gap.

### Phase-dependent peaks

Consider all bins of age width $0<q\le1$ with endpoints $t=\phi+kq$ in $(0,1]$. Score a phase by its maximum rate $[X(t)-X(t-q)]/q$. Optimize each flank's phase separately. Let $v(t)$ be the inverse of the native time map, $G(t)=f(v(t))$ and $J(t)=G(t)-G(t-q)$. The rate is $1+\gamma J(t)/q$.

For H>0, J is strictly increasing then strictly decreasing. Before q its derivative has the sign of $f'(v(t))$. After q the derivative compares two values of $f'/(1-af')$, so its sign is that of $2-3[v(t)+v(t-q)]$. The turnover is unique. For q<1, $J(0)=0$, $J(q)>0$ and $J(1)<0$. There is a unique $t_0\in(0,1-q)$ with $J(t_0)=J(t_0+q)$, as the two endpoints must bracket the maximum and move on opposite monotone branches. The common value is positive. Every phase hits their closed interval of length q. The phase through both endpoints attains the minimum peak. For q=1 the endpoint at 1 alone attains the background rate. This proves a strict excess for every phase whenever q<1.

The following formulas give the extremal J values.

* **Maximum.** For $q\ge t(2/3)$ use $4/27$. For smaller q the native endpoints sum to 2/3. Their distance d solves $q=d[1-a(1/3-d^2/4)]$, giving $J=d(1/3-d^2/4)$.
* **Minimum phase peak.** For $q\le t(1/3)$, equal neighboring increments in age and G imply equal native lengths d. The centered second difference of f vanishes at the middle point 1/3. Thus $q=d[1-a(1/3-d^2)]$ and $J=d(1/3-d^2)$. These roots are unique on the indicated branches since their time differences increase with d. At larger q below one the first bin starts before zero. Solve $2G(t_0)=G(t_0+q)$ with $0<t_0\le\min(q,1-q)$ and use $J=G(t_0)$.

![PCHIP rates on the intact flank and the best achievable worst bin rates across direct monotone cubics](pulse.svg)

**Figure 1.** Panel A uses H=4 and g=1. Panel B addresses the different, wholly internal bin problem below. Curves describe separate optimizations at each width.

## What any direct monotone cubic must allow

Consider continuously differentiable nondecreasing depth(age) fits of degree at most three on each dated interval with no added knots. For a fixed q take the largest rate over **both** flanks and all bins wholly inside either one, allowing arbitrary alignment. At q=0 take the largest derivative. Minimize that largest rate over fits.

Write $c=(2-\sqrt{1-3q^2/4})/3$. The sharp minimum is

$$
\begin{cases}
1+(1-3p)(1-2c), & p\le1/3,\\
1, & p>1/3,\quad q\le1/2,\\
1+(3p-1)(1-q)(1-2q), & p>1/3,\quad q>1/2.
\end{cases}
$$

For a pause H>2g the first branch forces excess at every width q<1 for at least one placement. This conclusion concerns a maximum over alignments. It is weaker than the every-phase assertion for the specified PCHIP rule.

**Proof.** Let the outside and inside derivatives of an oriented flank be $1+u,1+w$. Nonnegative gap derivative at its midpoint requires the sum of the two gap-end slopes to be at most 6p. At least one flank therefore has $w\le3p-1$. For a bin centered at z on this flank, direct integration gives

$$
1+u(3z^2-4z+1+q^2/4)+w(3z^2-2z+q^2/4).
$$

The first coefficient vanishes at c within $[q/2,1-q/2]$, and the second equals $2c-1$. This proves the first lower bound. Choose $w=3p-1$ on both flanks and $u=w(6c-2)/(4-6c)$. The resulting quadratic in z is concave with its maximum at c, including the constant limiting case.

For $p>1/3$, the average of the two end-bin rates is $1+(1-q)(1-2q)(u+w)/2$ and the center-bin rate is $1-(1-q^2)(u+w)/4$. One is at least one if $q\le1/2$. Unit flank slopes attain it. For longer bins the larger endpoint rate is

$$
1+(1-q)[(1-2q)\min(u,w)+(1-q)|u-w|].
$$

This proves the last lower bound using $w\le3p-1$. Set $u=w=3p-1$ on both flanks. The quadratic is convex with equal maxima at the endpoints. All longer-than-half bins overlap the center, allowing every such average on a given flank to fall below the whole-interval average.

In every construction set all remaining knot slopes to one. On each piece the slopes divided by that piece's secant lie in [0,3]. At the four corners of this square the normalized derivatives are $6z(1-z)$, $3z^2$, $3(1-z)^2$ or $3(2z-1)^2$. Affine dependence on both slopes proves nonnegativity throughout. This checks the full chronology, including the outer undisturbed pieces. Alternatively a cubic **age(depth)** fit with all slopes one has age derivative at least one everywhere and hence no above-unit inverted rate. This last fit is free to differ from PCHIP.
