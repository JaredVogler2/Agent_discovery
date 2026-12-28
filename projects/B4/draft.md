# Removing the segment mean can reverse low-frequency Welch peak rankings in either direction

Methods note for review · 28 December 2026 · Possible venue *IEEE Signal Processing Letters*. Authorship and priority unresolved.

## Abstract

With periodic Hann tapering and no zero padding, subtracting each segment's arithmetic mean changes only the first positive Fourier bin below Nyquist. For a cosine of uniform random phase the sign of the power change alternates across four frequency ranges, with a crossover tending to 3.07 cycles per segment. We construct records with two resolved low-frequency peaks whose order reverses in either direction under mean removal, independently of initial phases. A tone half a bin below Nyquist increases the first bin's leakage relative to leaving the mean intact by a factor asymptotic to $N^6/(5\pi^6)$, yet the resulting power decays as $N^{-2}$. We give the sharp supremum of this ratio and distinguish expectations from coherent single-record effects. These are analytic and synthetic results under a specified implementation.

## Context and conventions

Welch's method averages modified periodograms [1]. Window responses and leakage are standard [2], and recent work addresses finite-sample bias of quadratic estimators [3] and unknown means [4]. This question concerns one implementation detail. How does centering each segment *before* tapering affect the ordering of the first nonzero bin versus a separated peak? SciPy 1.17.0 uses periodic Hann, constant detrending and arithmetic averaging by default [5]. We use its spectrum scaling and compare with detrending disabled.

Take even $N\ge16$, no zero padding, and $w_n=(1-\cos(2\pi n/N))/2$ for $0\le n<N$. Frequencies are cycles per segment. For a unit cosine at frequency $u$ with uniform phase, let $K_k$ be expected one-sided power at interior bin $k$ divided by $1/2$. Raw means tapering without centering. Adjusted means subtracting the unweighted segment mean and then applying the same taper. A prime denotes adjustment.

## Exact change in the first bin

The taper's DFT has values $N/2,-N/4,-N/4$ at indices $0,1,N-1$ and vanishes elsewhere. Hence the first positive tapered coefficient changes by $D/4$, where $D$ is the untapered segment sum. All interior bins above 1 are unchanged for every input. This simple identity does not fix the direction of the power change.

For noninteger $0<u<N/2$, put $\alpha=\pi/N$, $x=\alpha u$, $s=\sin^2x$, $A=\sin^2\alpha$, $B=\sin^2(2\alpha)$ and $G=e^{i\pi u}\sin(\pi u)$. The rectangular complex sum for frequency $u+j$, integer $j$, is $G[\cot(x+j\alpha)-i]$ by a geometric series. Applying the three taper weights gives $G a(y)/4$ at $y=x\pm\alpha$, where

$$
a(y)=2\cot y-\cot(y-\alpha)-\cot(y+\alpha)
=\frac{-2A\cot y}{\sin^2 y-A}.
$$

Let $a_\pm=a(x\pm\alpha)$. Averaging phase cancels cross terms between the two signed components of a real cosine. With coherent gain $N/2$,

$$
K_1=\frac{|G|^2}{4N^2}(a_-^2+a_+^2),\quad
K'_1=\frac{|G|^2}{4N^2}\sum_{\pm}[(a_\pm+\cot x)^2+1].
$$

Combining cotangent pairs gives

$$
K'_1-K_1=\frac{|G|^2}{2N^2}
 \frac{(1-4A+2B)s^2+(3A-3B+2AB)s-AB}{s(s-A)(s-B)}.
$$

The quadratic has positive leading coefficient and negative constant. At $B$ it equals $2B(1-B)(A-B)<0$, and at 1 it equals $(1-A)(1-B)>0$. Its unique positive root determines a frequency $u_*$ strictly between 2 and Nyquist. For noninteger tones the resulting sign chart is

|Frequency|Effect on first-bin power|
|---|---|
|$(0,1)$|Decrease|
|$(1,2)$|Increase|
|$(2,u_*)$|Decrease|
|$(u_*,N/2)$|Increase|

At $u_*$ the change is zero. At integer frequencies above zero the segment sum is zero, and DC alone is removed. Dividing the polynomial by $\alpha^4$ and taking the small-angle limit at its positive root gives $u_* \to \sqrt{(9+\sqrt{97})/2}$. The finite-size crossover is 2.90759 at $N=16$ and 3.06921 at $N=256$.

## Relative gain and its absolute size

For $u=N/2-1/2$, the two raw coefficients are asymptotic to $-3\alpha^3$ and $\alpha^3$. The imaginary parts added by centering have unit magnitude inside the normalized sum. Thus

$$
K_1\sim\frac{5\pi^6}{2N^8},\qquad K'_1\sim\frac1{2N^2},\qquad
K'_1/K_1\sim\frac{N^6}{5\pi^6}.
$$

A high-frequency line can therefore matter relative to weak low-frequency lines. The large ratio does not imply large absolute leakage. For instance, at $N=1024$ adjusted $K_1$ is about $4.77\times10^{-7}$.

**Sharp bound.** For the ratio of phase-averaged powers, over all tones with $K_1>0$, the unattained supremum is

$$
U=1+\frac{\cos^2(2\alpha)}{4\sin^4\alpha\tan^2\alpha}.
$$

To see this, first suppose $2<u<N/2$ is noninteger. Write $y=\pi/2-x$. Directly factoring $\sin^2(x\pm\alpha)-A$ yields

$$
s(a_-^2+a_+^2)=4A^2
\sum_{\pm}\tan^2(y\pm\alpha)\sec^2(y\pm2\alpha).
$$

The plus term has the larger factor of each kind. The sum of products is therefore at least twice the product of the two factor averages. The factors are even and strictly convex on $(-\pi/2,\pi/2)$, so by reflection and convexity the expression exceeds $8A^2\tan^2\alpha\sec^2(2\alpha)$ for $y>0$. Also $a_-+a_+<0$, since $\sin x\,a_-=-2A\tan(y+\alpha)\sec(y+2\alpha)$ dominates in absolute value its counterpart with minus offsets. Consequently

$$
K'_1/K_1=1+\frac{2[1+\sin x\cos x(a_-+a_+)]}{s(a_-^2+a_+^2)}<U.
$$

As $y$ approaches zero both inequalities approach equality, although the common factor $|G|^2$ vanishes at Nyquist itself. In the other gain region $1<u<2$, $\sin x\,|a_-|=2A\cot(x-\alpha)/|\sin(x-2\alpha)|\ge 2\cos\alpha$. The triangle inequality bounds the ratio by $(1+\sqrt{2}/(2\cos\alpha))^2<3<U$. Integer tones with nonzero response give ratios zero or one. For finite mixtures of uncorrelated lines with independent uniform phases, the ratio of expectations is a raw-power-weighted average of contributing ratios. A [separate polynomial proof](bound-review.md) verifies the same supremum.

## When does bin order reverse?

For independent uniform phases, take one cosine of unit amplitude at u and a second cosine of amplitude h exactly at bin 4. The second tone contributes nothing to bin 1. A strict reversal in expected power occurs exactly when $h^2$ lies strictly between $K_1(u)-K_4(u)$ and $K'_1(u)-K_4(u)$. The order of those endpoints gives the reversal direction. To require actual peaks we separately compare bin 1 to 2 (excluding DC) and bin 4 to both 3 and 5. These comparisons must each be strict in both analyses.

The [registered record experiment](protocol.md) used eight half-overlapped segments and N=32, 64, 128, 256 or 512. Each phase varied independently over the eight multiples of π/4 from 0 to 7π/4. The control consists of C without its remote high-frequency line.

|Record|Frequencies and cosine amplitudes|Bin 1 versus bin 4|Reversals / records|
|---|---|---|---:|
|A|0.75 at 1, 4 at 0.9|Higher to lower|320 / 320|
|B|1.25 at 1, 4 at 1|Lower to higher|320 / 320|
|C|1 at 1/(4N), 4 at 1/(2N), N/2−0.5 at 1|Lower to higher|2,560 / 2,560|
|Control|1 at 1/(4N), 4 at 1/(2N)|Lower throughout|0 / 320|

These primary results are phase-independent by design. A cross term for signed tone frequencies with difference Δ is multiplied by the average of $\exp(i\pi j\Delta)$ over j=0,…,7. This vanishes for every quarter-integer multiple of a cycle difference except even integers. In A and B the off-grid line cancels against its opposite and against the integer line. In C the remote line cancels likewise. The integer tones at 1 and 4 have disjoint supports on the tested positive bins, and the opposite image of each integer tone contributes zero there. Thus the phase-averaged prediction is also the actual averaged spectrum at bins 1 through 5 for arbitrary initial phases in these designs.

![Single-tone sign chart with holes at zero raw and adjusted powers, and comparisons across four synthetic records](rank.svg)

**Figure 1.** At N=32 the first-bin response changes sign between consecutive integer intervals near DC. Open circles mark common zeros where the plotted relative difference is undefined. The second panel compares the peak ratios for the specified mixtures.

## Numerical checks and sensitivities

The [first plan](protocol.md) was committed at 7c2ed5a before testing. A four-phase transform sweep at 1/32-bin spacing for N=16 through 256 in powers of two included 7,941 tones. Kernel errors were below $3\times10^{-15}$, all 7,688 nonintegral signs agreed, and higher interior power differences were below $6\times10^{-16}$. The half-bin-below-Nyquist ratio divided by its asymptotic expression was 0.99993835 at N=1024. These comparisons use exact phase cancellation and floating numerical checks, with no population sampling.

For full records, SciPy mean Welch spectrum values in bins 1–5 differed from the summed single-tone predictions by less than $7\times10^{-16}$. All specified local maxima and orders cleared the registered $10^{-12}$ tolerance. Symmetric Hann with eight segments and periodic Hann with seven segments gave the same reversal counts on the tested grid, though their peak powers varied with phase. A rectangular window yielded no reversals. The [independent assessment](review.md) used direct tone projections and high-precision geometric sums.

After seeing the initial results we [registered the supremum check](supremum-plan.md) at c1820a6. None of 44,220 noninteger grid ratios reached the bound. Across 540 near-Nyquist comparisons using 85-decimal-digit arithmetic, the largest relative discrepancy between finite geometric sums and the trigonometric expression was below $10^{-67}$. At offsets of $2^{-40}$ bin, every ratio was strictly below the bound by a relative gap smaller than $1.3\times10^{-24}$.

## Limits and implications

Changing from spectrum to density scaling multiplies both compared powers by the same constant at fixed taper and sampling rate. Changing the taper, padding, centering convention or across-segment averaging can change the mechanism. Unconditional sign and ratio laws here concern phase-averaged powers. They do not predict the sign on every realized segment. The coherent examples deliberately use a phase-canceling hop and record length. The remote tone case also requires very weak low-frequency comparison lines. No measurements of artifact prevalence or detector errors were made.

For an unpadded periodic Hann analysis whose interpretation hinges on bin 1, reporting the rank with and without segment centering directly checks this sensitivity. A mean offset itself can affect the uncentered rank, so this comparison alone cannot select a correct physical line. Which detrending choice is appropriate depends on the signal model.

## References and availability

1. Welch. [The use of fast Fourier transform for the estimation of power spectra](https://doi.org/10.1109/TAU.1967.1161901).
2. Harris. [On the use of windows for harmonic analysis with the discrete Fourier transform](https://doi.org/10.1109/PROC.1978.10837).
3. [Bias correction of quadratic spectral estimators](https://arxiv.org/abs/2410.12386).
4. [Non-asymptotic analysis of classical spectrum estimators for mixing time-series data with estimated means](https://arxiv.org/abs/2504.00217).
5. [SciPy 1.17.0 spectral implementation](https://github.com/scipy/scipy/blob/v1.17.0/scipy/signal/_spectral_py.py#L515).

[Reproduction](README.md) · [Literature screen and access limits](sources.md). Novelty remains uncertain.
