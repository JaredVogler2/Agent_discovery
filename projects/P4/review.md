# Held-out first pick contrast

The lead received the registered schedules before investigator results. The investigator indicated some numerical brackets touched a boundary while the unrestricted calculation was underway. The [independent script](predict.py) uses only the deterministic design and rational arithmetic. Run `python3 -B predict.py > predict.txt`.

Omit the first difference. The final station is observed twice against the reference. Fit its unique affine offset and evaluate it on the incoming edge day. Adding the measured edge difference gives one value of the preceding station's offset. Together with its individual reference reading this determines the next affine function. Repeat to predict the omitted reading. The script propagates coefficients of this prediction back to the raw differences. All interpolation coefficients and their complements are nonzero because all days are distinct. The raw predictions without the first difference form a square invertible map by this construction.

The held-out residual is therefore a linear functional vanishing on the nuisance space with coefficient −1 on the first difference. Divide its absolute value by the sum of the absolute coefficients to obtain the distance in maximum norm. The lower bound follows by the triangle inequality. Residuals proportional to the coefficient signs achieve it because the nuisance image has codimension one. This also shows why deleting any row removes the single identifying restriction.

The [results](predict.txt) match all extrema over 120, 5,040 and 362,880 permutations and verify the two geometric formulas and the factorial bound on every registered size, including the reflected calendars. This test does not assess bounded slopes or validate a velocity model.

## Leading constant

For the [extension](extension.md) I used the same interpolation logic without storing the entire contrast. For incoming day t and domino (a,b) the multiplier on the next edge is z=(t−a)/(b−a). Write Uᵢ for the product of the absolute multipliers through i, starting at U₀=1. The sum S of absolute contrast coefficients is

    1 + Σᵢ Uᵢ₋₁ (|zᵢ| + |1−zᵢ|).

This is at least 2. The first i numerator distances use 2i distinct days. The largest possible sum of these distances is at most i(2m+1−i) by pairing the i highest and lowest days. Denominators are at least one. Hence Uᵢ≤(2m+1−i)ⁱ. For i=m−r this bound divided by (m+1)ᵐ is at most (e/(m+1))ʳ by 1+x≤exp(x). Summing a geometric tail bounds all preterminal contributions by O((m+1)ᵐ/m). The last term is at most 2Uₘ+Uₘ₋₁.

In D, numerator lengths differ by O(1) from m+1. In the odd construction, the upper and lower days are paired with the middle day unused. In the even construction, consecutive low indices differ by at most two. The middle day is used instead of the last high day, losing at most four in the sum. Denominators are one. Expanding log of each distance divided by m+1 gives total O(1/m) since the signed deviations sum to O(1) and the squared deviations sum to O(m). Thus the last term alone is asymptotic to 2(m+1)ᵐ.

Reflection gives a first numerator of one and denominator m+O(1). At every subsequent interior domino the incoming day was paired with that spoke in D, again giving numerator one. The denominator spans adjacent dominoes of D and is m+O(1). The final multiplier remains bounded since the original probe and left reference are separated by m+O(1). Thus all terms after the first domino sum to O(1/m) and S tends to 2. Together these estimates yield K ∼ e mᵐ. Run `python3 -B domino_check.py > domino_check.txt` for a finite check. The [columns](domino_check.txt) give m, S(D)/(2(m+1)ᵐ), S(reflected D), and the ratio normalized by mᵐ. At m=1024 the last entry is 2.69722236.

## Supplementary title search

The lead checked the first six Crossref bibliographic titles per query on 2026-12-28 UTC.

- network clock synchronization affine drift graph rigidity schedule sensitivity pairwise offset time
- seismic double differences affine station clock drift repeating earthquake velocity changes

Candidates included work on [seismic clock drift correction](https://doi.org/10.1016/j.eqrea.2022.100199) and [joint offset and drift compensation](https://doi.org/10.1109/icc.2018.8423047). This additional metadata check leaves priority unresolved.
