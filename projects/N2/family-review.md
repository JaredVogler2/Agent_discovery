# Family review • exact tradeoff at total rate F

Lead analysis after seeing the exploratory correction and output in [family.csv](family.csv). No field observations used. Let Aᵢ be the lower-discharge member at time iM and Bᵢ the higher-discharge one at time ((i+1) mod k)M+1. The stage decreases by one within each pair. Set T=(k−1)M−1. The first k−1 pair durations are M+1, and the last is T. Hence the minimum free rate F is 1/min(M+1,T). This explains the 24 failed predictions for k≥3. Across pairs the discharge and stage orders agree.

Take a free component of rate r and common shift z of rate s=F−r. At each pair of duration Dᵢ the necessary condition is

    z(Aᵢ) − z(Bᵢ) ≥ 1 − r Dᵢ.

Summing these differences and regrouping by time block gives at most ks because the observations inside each block differ in time by one. Since ΣDᵢ=2T+k, necessarily r ≥ k(1−F)/(2T). The same sum without fixing the total shows that a pure common shift requires at least unit rate. Unit rate suffices by setting each block's first shift to one and second shift to zero.

## Equality witnesses

Take r at its lower bound and s=F−r.

* For k≥3, F=1/(M+1) and r=(F+1/T)/2. Set z(t)=−st. For the first k−1 pairs, s(M+1)=1−r(M+1). For the last, −sT=1−rT.
* For k=2, F=1/(M−1), r=(M−2)/(M−1)² and s=1/(M−1)². Use slopes −s, +s, −s on [0,1], [1,M], [M,M+1]. The first pair has difference −s(M−3)=1−r(M+1) and the other s(M−1)=1−r(M−1).

Both shifts vary over a range at most kM/(M−1), less than the inter-pair stage spacing 10k−1. No comparison between different pairs binds. To realize the residual stages hᵢ−z(tᵢ), take the maximum of hᵢ−z(tᵢ)−r|t−tᵢ| over observations with qᵢ≤q, including a constant lower floor beneath every residual observation. This function is nondecreasing in q and r-Lipschitz in time. Each observation attains its required residual because all earlier discharge constraints hold. This proves exactness without assuming that a shorter cycle cannot be more restrictive.

[Arithmetic check](family_check.py) uses Python 3.12 and the standard library. Run `python3 -B family_check.py` to test the 27 rows against these witnesses.
