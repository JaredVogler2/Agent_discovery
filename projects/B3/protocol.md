# B3 | Finite crossings of an attenuated decay

Analytical exploration prior to fresh computations. The observables are equality times, with no measured waveform or fitted detector response. Synthetic identifiability study only.

## Model and proposed advances

An envelope satisfies A' = −α A − β A^(p+1), α>0, p>0, A(0)>0 and β A(0)^p/α > −1. The primary law is cubic, p=2. At an anchor t compare an attenuated signal with the later direct signal to find s such that H(A(s))=H(g A(t)), with strictly increasing shared H and one fixed gain 0<g<1 before H. A known gain or a closed interval strictly within (0,1) is available. Independent timing boxes for each t,s have positive times, ordered disjoint t windows, ordered disjoint s windows and s lower strictly above the paired t upper. The recorded information consists of these boxes and the fact of a match, with no cross-event response amplitudes.

Set λ=pα, h=β A(0)^p/(α+β A(0)^p)<1 and a=g^(−p). Exploration suggested exp(λs)=a exp(λt)+(1−a)h. Predict the following.

1. No single unattenuated monotone trace identifies the law. Two exact matches determine λ and h for known gain, when compatible. For unknown constant gain three exact matches determine λ,a,h except for linear damping, where only a delay is learned. The sign is identified via delay ordering. Absolute amplitude scale remains free.
2. For independent timing boxes the compatible λ set is an interval, possibly empty, a singleton or open at an end. Seek a sharp test by plane halfspaces in a and intercept, checking pairs and triples of exponential coordinates, including the strict physical constraint h<1. Predict each infeasible experiment has an infeasible subset of at most six matches. Give a means of reconstructing all compatible normalized damping strengths at each λ. Require proofs, including boundary cases. A missing proof or counterexample rejects that part.
3. Unknown gain confounds power p via the invariants. A wrongly assumed p=1 with the same exact known gain should fail on any three exact nonlinear matches. Small gain drift can hide weak nonlinearity.

## Deterministic checks

* Exhaust t anchors (2,4,6) with t upper optionally increased by 1 independently. Use s lower from all increasing triples of integers 3..12, s upper optionally increased by 1 independently. Retain the stated window conditions. Compare exact rational linear elimination with the proposed pair/triple conditions at exp(λ)=5/4,3/2,2,3,4 for a intervals [2,2], [4,4], [2,5], [4,16]. Check no holes on this grid and preserve failed cases. The mathematical proof is primary.
* Simulate t=1..8, g=1/2, λ=log(2), h=−1/2,0,1/64,1/2. Exact s=log₂(4·2^t−3h). Test equivalences and degeneracies analytically. Quantize each s outward to consecutive grid boundaries at 32,128,1024 ticks per unit (collapse if on grid). Also test with t windows ±one tick. Compare known g with g in [0.495,0.505]. Compute sharp normalized λ/log(2) interval endpoints numerically, targeting absolute error below 10⁻⁷. Cross-check the true parameter, interior membership and exterior rejection by direct elimination. Preserve singleton and open endpoint distinctions. Expect strong nonlinear signs identified throughout, weak positive case compatible with linear damping on the coarse grid and separated on the finest. Wider boxes and gain ranges cannot shrink a feasible interval.
* For the same exact synthetic cases test the alternative linear law at the same α with per-match gain within 0.5% relative of 1/2. Predict full mimicry for h=1/64 but failure at h=±1/2. Compare exact gain, unknown gain and the p=1 rival. Timing windows are uncertainty sets, not random errors. No multiple-comparison inference.

All inputs are specified here for review. Recheck originality against the precise findings. Adjacent work on nonlinear decrement and radiometric calibration rules out broad claims of novelty for decay fitting or a gain ambiguity.
