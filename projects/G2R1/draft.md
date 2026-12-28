# Which lost visits most damage a two-season parallax program?

*Technical note for review. Authorship and priority remain open.*

## Abstract

Suppose an astrometric program measures one coordinate twice per year at two annually repeated phases, fitting position, proper motion and parallax. For an arbitrary budget of missed visits, least favorable parallax information reduces to two cases. The losses either concentrate in one season or divide as evenly as possible between seasons. Both cases occur, and the worst dates within each allocation follow an explicit rule. Direct projection on 623,571 retained sets agreed exactly. In a restricted circular-orbit schedule search, shortening the separation below half a year increased worst-case information by up to 3.37% for designs with lost visits. This latter result depends on the design family and assumes equal errors.

## Why lost visits matter

Peak parallax observations provide strong contrast. In practice, schedulers also balance measurement times to reduce degeneracy with proper motion [1,2]. For a fixed design, losing one of two annual phases entirely makes parallax inseparable from position. Well before that threshold, families of visit losses can weaken precision without destroying rank. We study this intermediate regime. The objective is a least-trimmed-squares residual [3] of the design factor on time. No measured stellar positions are trimmed.

## Model

For Y≥2 successive years, observe at times $y$ and $y+h$, $0<h<1$, where $y=0,\ldots,Y-1$. The measured coordinate is modeled as position plus linear proper motion plus signed parallax times a known repeating factor. The early and late factors differ by $\Delta\ne0$. For independent equal-variance errors the inverse variance of the fitted parallax equals the residual sum of squares of the factor after fitting a constant and time, divided by the per-visit variance. Report this residual sum as information $I$ for unit noise. The geometry does not require a Gaussian assumption.

### Least favorable erasures

Let $0\le k<Y$ visits be lost. Write u,v for retained early and late counts and $m=u+v=2Y-k$. Define

$$H=\frac{u^3-u+v^3-v}{12},\qquad
I_*(u,v)=\frac{\Delta^2}{1/u+1/v+(h+k/2)^2/H}.$$

**Theorem.** At fixed u,v the minimum information is $I_*(u,v)$. Keep the first u early visits and the last v late visits to attain it. Across allocations the lower of the following two values suffices.

1. Use $(u,v)=(Y,Y-k)$.
2. Use $(u,v)=(\lceil m/2\rceil,\lfloor m/2\rfloor)$.

At k=Y one season can disappear and the minimum is zero. With k<Y both seasons survive and at least one has repeated times. A nonconstant two-valued factor then cannot be affine in time, so parallax remains identifiable.

**Proof.** Let W be the sum of squared time deviations from each season's own retained mean and d the difference of the two means, late minus early. With $B=uv/m$, centered sums of squares of the factor and time equal $B\Delta^2$ and $W+Bd^2$ respectively. Their centered cross-product is $B\Delta d$. Subtracting the squared cross-product divided by the time sum of squares gives $I=\Delta^2/(1/u+1/v+d^2/W)$.

For u distinct integer years the within-group sum of squares is the sum of all unordered squared pairwise distances divided by u. Each sorted pair distance is at least its difference in ranks. Thus consecutive years minimize that sum, at $(u^3-u)/12$. The same holds for v. The difference between the late and early *year-index* means lies in $[-k/2,k/2]$ by choosing the earliest and latest possible sets. Consequently $|d|\le h+k/2$. The proposed retained sets attain both the minimum W and maximum absolute d.

For fixed m put $p=uv$. Then $H=m(m^2-1-3p)/12$ and the inverse information times $\Delta^2$ is

$$\frac{m}{p}+\frac{12(h+k/2)^2}{m(m^2-1-3p)}.$$

This is convex in p on the interval between its admissible endpoints. Its maximum is attained at one endpoint. The smallest product uses a full season and the largest uses counts differing by at most one. This proves the result.

**Switching rule.** Write $p_- =Y(Y-k)$ and $p_+=\lfloor m^2/4\rfloor$. When these differ, even splitting is more damaging exactly when

$$(h+k/2)^2 > \frac{m^2(m^2-1-3p_-)(m^2-1-3p_+)}{36p_-p_+}.$$

This follows by subtracting the two denominators and canceling $p_+-p_-$. Equality is a tie. Concentrating losses reduces the usable count of paired phases. Splitting losses can instead reduce the within-season baseline more strongly, leaving proper motion harder to separate.

### Choosing the separation

For a circular orbit with a unit projected sinusoid, center the two epochs around a zero crossing so $|\Delta|=2\sin(\pi h)$. Centering maximizes contrast at fixed h when orientation and date constraints permit it. For each allocation the numerator is stationary at $h=1/2$ while the denominator is strictly increasing there. Slightly reducing h improves both candidate values, and therefore their minimum. This is local to the repeated two-phase design. The four-visit 1–2–1 schedule discussed by Reid [1] lies outside this family.

## Exact and numerical checks

The [protocol](protocol.md) fixed years 2 through 9, separations 1/4, 1/2 and 3/4 of a year, and all losses up to Y. We computed centered Gram determinants directly on every retained set. Across 648 allocations in 156 designs the greatest absolute error was zero, including the explicit attaining sets. The next table counts strict failures of each proposed shortcut among the 44 cases with k<Y per separation. When the two prescriptions agree neither fails.

|Annual separation|Always concentrate|Always split evenly|
|---|---:|---:|
|1/4|14|14|
|1/2|19|9|
|3/4|23|5|

For two losses and half-year spacing, at Y=3 the worst information per squared contrast is 4/13 with equal losses, compared with 24/59 after losing two from one season. At Y=6, concentrating losses gives 60/31, below the even split's 80/41.

![Two exact examples and gain from a seasonal adjustment](figure.svg)

We then searched separations 120 through 182 days and exactly half a 365-day year for 2 through 12 years and loss budgets zero, one and Y−1. In four of the 21 distinct designs with losses, the best circular-orbit information exceeded the half-year reference by more than 1%. The largest relative gain was 3.368% for Y=2 and k=1, from 1.142857 to 1.181350 at 161 days. This corresponds to about a 1.64% reduction in formal standard error. Three surviving visits leave no residual degrees of freedom for estimating noise. At Y=12 with one loss the gain was only 0.0042%. These values do not estimate probabilities of losing visits.

As a sensitivity check take eccentricity 0.0167 with the coordinate proportional to $\sqrt{1-e^2}\sin E$, eccentric anomaly E given by $E-e\sin E=\pi h$ at the late visit relative to the crossing. Symmetry supplies the opposite early factor. Bisection tolerance was $10^{-13}$ radians. At Y=2 and k=1 the optimum moved to 160 days with 4.02% gain over the eccentric half-year reference. Holding 161 days gave 4.01%. The [complete table](seasonal.csv) includes weak gains and all comparison designs. Eccentricity here changes the two factors without disturbing their annual repetition.

## Interpretation and limits

The two candidate allocations replace a combinatorial search for this design. They need not be worst under nonrepeating factors, heteroscedastic or correlated errors, arbitrary annual shifts, moving visibility windows or joint fits of multiple coordinates. The calculation assumes a linear astrometric model and no binary or acceleration terms. The orbit orientation and available dates are illustrative. Exact repetition can fail for actual barycentric timestamps. A useful next test is to bound the departure from these predictions using a real telescope's allowed dates, target-specific ephemerides and calibration covariances. Prior work on two-treatment designs under linear trends needs additional checking. A concise mathematical note may fit *Research Notes of the AAS* after priority review. A practical scheduling validation would be more suitable for *PASP*.

## References

1. [Reid, Techniques for Measuring Parallax and Proper Motion with VLBI](https://arxiv.org/abs/2301.04756), section 3.
2. [Reid et al., Techniques for Accurate Parallax Measurements for 6.7-GHz Methanol Masers](https://arxiv.org/abs/1706.03128).
3. [Klouda, BSA – exact algorithm computing LTS estimate](https://arxiv.org/abs/1001.1297).

[Search record](sources.md) · [Lead search](lead-search.md) · [Independent review](review.md) · [Reproduction](reproduce.md)
