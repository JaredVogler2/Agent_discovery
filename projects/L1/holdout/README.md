# Fixed-graph validation on 2025 interchange reports

The [plan](plan.md) was committed at 66d571c after seeing the original six test weeks. The two 2024 training windows reproduced 20 vertices and 51 edges with byte-identical training output. Six new weeks used 309,600 rows from the EIA-930 [second half file](sources.csv), retrieved 2026-12-28 UTC. No actual timing fault was diagnosed.

|Cases|Joint clean|Local clean|Joint robust|Local robust|
|---|---:|---:|---:|---:|
|240 displacements|236|234|228|192|
|228 with ≥3 visible incident labels|228|226|228|192|
|6 unaltered weeks|4|6|4|5|
|240 displacements after 100 MW rounding|210|178|86|0|

Robust means correct under every substitution of up to one retained label, with erasures fixed. Both raw predictions held. Joint robustness reached 95%, and deleting any week left the joint method ahead by 4 to 36 trials out of 200. July supplied 32 of the 36 extra successes. The joint method abstained on two unaltered weeks. The visible-label subset conditions on measurement outcomes. Injections share weeks and edges, limiting generalization.

From here use Python 3.12 and NumPy 2.3.5 for the second implementation.

```sh
python3 -B validate.py >validation.txt
python3 -B independent.py >review-results.txt
sha256sum -c SHA256SUMS
```

The [original verifier](../review_check.py) replayed on the combined windows agreed on all four decisions for [492 trials](trials.csv), including controls. See [weekly results](validation.txt) and [checks](review-results.txt). Optional `python3 -B fetch.py` regenerates the 2025 input and source log in a disposable copy. Source files may change. The 2024 subset is read locally. No random draws.

## A simpler comparator

After seeing 2025 joint and local-fraction outcomes, we registered the [count check](count-plan.md) at 6c51cb7 and applied the original exploratory comparator. Restrict signed candidates to those matching a strict majority of available incident labels, then choose the largest number of matches. Ties abstain and an empty set returns null.

Both directional predictions held. Robust successes on raw displacements were 227/240 by count versus 228 joint and 192 by fraction. No single weekly omission gave counts the lead over joint, and omitting August yielded a tie. For rounded reports the count rule led joint 91 to 86. Clean unaltered weeks favored counts 6 to 4 on raw data and 6 to 0 after coarsening. This limits any claim of a general joint advantage. It is an additional check on the same trials.

Run `python3 -B counts.py >counts.txt` after validation. See [weekly totals](weekly.csv) and [omission differences](counts.txt).
