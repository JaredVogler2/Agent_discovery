# A polynomial proof of the sharp ratio bound

Independent lead derivation after [registration](supremum-plan.md). Assume periodic Hann, no padding, unweighted mean subtraction before tapering and phase-averaged first-bin power.

Write $\alpha=\pi/N$, $x=\pi u/N$, $c=\tan^2\alpha$ and $r=\sqrt c\cot x$. For $N\ge16$, $0<c<1/20$ by $\sin\alpha\le\alpha$ and $\cos\alpha\ge 1-\alpha^2/2$. By sampling and reflection take $0<u<N/2$, treating integer tones separately.

The rectangular sum at frequency $u-k$ is $(1-e^{2\pi i u})(1+i\cot(x-k\alpha))/2$. The normalized Hann transform combines three adjacent sums with coefficients $-1/2,1,-1/2$ and divides by $N$. Suppressing the common complex factor, the raw term at $y=x\pm\alpha$ is purely imaginary with coefficient

$$
\cot y-\tfrac12(\cot(y-\alpha)+\cot(y+\alpha))
=\frac{-\sin^2\alpha\cot y}{\sin^2 y-\sin^2\alpha}.
$$

Mean removal adds $(1+i\cot x)/2$ because the normalized Hann response at either one-bin offset is $-1/2$. The two signs represent two sidebands, conjugating one without affecting power. Phase averaging cancels cross terms.

Set $D(r)=(1+r)(1+2r-c)$, $E=D(r)D(-r)$ and $X(r)=-(r-c)D(-r)$. Since $\sqrt c\cot(x+\alpha)=(r-c)/(1+r)$ the raw imaginary coefficients after scaling by $\sqrt c$ are

$$
a=(c+r^2)X(r)/E,\qquad b=-(c+r^2)X(-r)/E.
$$

Write $P=a^2+b^2$, $Q=(a+r/2)^2+(b+r/2)^2+c/2$ and $U=1+(1-c)^2/(4c^3)$, equal to the conjectured expression. The required ratio is $Q/P$. Expand

$$
4c^3 E^2(UP-Q)/(c+r^2)= c r^2 f_2(c)+r^4 f_4(c)+r^6 f_6(c)+r^8 f_8(c).
$$

The [four polynomials](bound_check.txt) are listed in increasing index order. Drop each positive nonconstant monomial and substitute $1/20$ for $c$ in each negative one. The resulting lower bounds exceed 1, 1, 25 and 7 respectively. Thus the difference is strictly positive for $r>0$. At $r=0$ the scaled raw power is positive and the difference is zero. Continuity therefore gives the sharp limit as the tone approaches Nyquist. The suppressed common factor goes to zero there, so both physical powers vanish.

At DC the ratio is zero. At tones 1 and 2 mean removal changes nothing. All higher integer tones through Nyquist have zero first-bin response in both analyses. Thus the supremum is unattained. For a finite mixture with independent uniform phases and positive total raw power the ratio is a raw-power-weighted average over contributing tones, hence also strictly below the bound. Coherent superpositions need separate treatment.

Run `python3 -B bound_check.py` with SymPy 1.14.0 for the exact expansion and rational lower bounds.

