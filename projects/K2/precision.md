# When the extra field has limited precision

[Follow-up plan](precision-plan.md) committed at 6918c4b. After fixing the bracket counts, compare equal-length codes of the global area numerator S, the local numerator T and the target marginal count M. The range [u,v] is known from those counts. A code q with b bits and N = v−u+1 permits exactly the integer interval from u+⌈qN/2ᵇ⌉ through u+⌈(q+1)N/2ᵇ⌉−1. Substitute these limits for the numerator extrema in the [original formulas](draft.md). For M use this interval directly.

|Extra bits|Global signs|Local signs|Direct signs|
|---:|---:|---:|---:|
|0|16|16|16|
|1|16|19|27|
|4|16|19|64|
|6|16|21|71|
|10|16|22|72|

Counts cover 72 primary comparisons at widths 2 through 10, reusing eight changes. The first prediction failed. Four bits for T preserved three of the six additional signs obtainable with exact T. All three losses occurred at width four. Preserving every local sign including width one required ten bits in the primary panel and nine in controls. The second prediction held. Four direct bits identified 64 signs compared with 22 even for exact local T. No equal-bit comparison favored local over direct on a particular sign in these panels.

The direct code requires permission and capacity to summarize the target itself. The result describes this finite panel and coding convention. It does not establish optimality or actual bulletin precision.

Run `python3 -B precision.py` then `python3 -B precision_check.py` here after the primary study. The [main run](precision.txt) checked 83,079 reduced groups. The [separate review](precision-review.md) used bisection in count space and confirmed all [field results](precision.csv). Both use standard Python.
