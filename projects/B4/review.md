# B4 independent numerical review • 2026-12-28 UTC

The lead worked from the protocol including predictions, before receiving investigator outputs. Run `python3 -B lead_check.py` using Python 3.12.14, NumPy 2.3.5 and mpmath 1.3.0. Compare with [this transcript](lead_check.txt).

The first block gives window, case, records, upward reversals and downward reversals for bin 1 versus 4, requiring both local maxima. D denotes C after removing the remote tone. The checker projects sine and cosine components onto the first five Fourier bins by direct matrix multiplication. It combines the complex projections for every initial phase before taking squared magnitudes, so any interference is retained. Across five segment lengths, all 3,200 periodic Hann records in A–C reversed as predicted. All 320 controls lacked a reversal. The seven-segment and symmetric Hann variants gave identical reversal counts. The rectangular window gave none.

Eight half-window shifts eliminate a cross term if the signed frequency difference is an integer multiple of one quarter but not of two cycles per segment. This follows by summing eight powers of exp(iπΔ). For signed pairs from the same integer tone this cancellation need not hold. In the periodic Hann examples the opposite signed integer tone has zero weight at the tested peak because its bin distance exceeds one. The checker also bounds the observed power spread across phase choices by 1e−12 for all five periodic bins. Counts under seven shifts do not imply phase independence.

The second block gives N, raw power, demeaned power and the ratio divided by the predicted asymptote. A 65-decimal-digit geometric sum with numerator two handles the half-integer frequencies. At N=1024 the normalized ratio was 0.99993835. Absolute demeaned power was only about 4.77 × 10⁻⁷. A large relative factor alone does not demonstrate practical importance.

The final block counts off-grid tones and positive changes. Both signed bin powers from a complex exponential together implement phase averaging for a real cosine. All 7,688 noninteger checks agreed in sign with the proposed expression. This is a finite numerical review. It does not establish the analytic result or novelty.

