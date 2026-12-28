# AD1 · Diffraction profiles and a repeated order

[Methods note and proofs](draft.md) · [Primary plan](protocol.md) · [Continuous extension](breadth-plan.md) · [Independent review](review.md) · [Search log](sources.md)

In a synthetic finite-variance model, adding a second order for one family yields a sharp worst-case variance contrast radius L/9. The 441-case factorial test did **not** produce the predicted exact integral-breadth collision. A separately registered construction gives matching breadths on continuous symmetric unimodal peaks with opposite variance rankings. No instrument or specimen data are presented.

## Replay

Run `sh replay.sh` from this directory. Tested with Python 3.12.14, mpmath 1.3.0, Matplotlib 3.10.8 and NumPy 2.3.5. No network access or random sampling. Font and numerical-library changes may affect output hashes. The [manifest](SHA256SUMS) covers code and generated data, diagnostics and graphics.

1. Primary registration a7d60b5. `python3 -B generate.py` builds [profiles.csv.gz](profiles.csv.gz). Locations equal (first + j)/3 for zero-based j indexing the space-separated numerators. Divide each numerator by denominator to get its probability. Grid pitch 1/3 is maintained even when many bins are empty. Each case includes q=1,…,5. IDs 1–441 are factorial, two0 and two1 the two-order examples, sharp0 and sharp1 the complete-profile ambiguity.
2. `python3 -B analyze.py > results.txt` computes [scores](scores.csv) from exact lattice masses, with 60-digit working precision for harmonics. The q=4 reflection is withheld algebraically from the initial identifiability comparison. Profiles were generated together, without an experimental blind holdout. The special examples do not enter the factorial counts.
3. `python3 -B independent.py > independent.txt` reconstructs [sign decisions](independent.csv) by rational Taylor bounds. `python3 -B compare.py > compare.txt` checks them and tabulates diagnostic errors separately for ties and unequal contrasts. The independent reviewer received profiles before scores.
4. Extension registration d7d0331. `python3 -B breadth.py > breadth.txt` computes exact [lattice coefficients](curves.csv) before continuous smoothing. `python3 -B figure.py` renders [Figure 1](figure.png) by convolving each unit bin with the specified triangular density. Both scripts use the same analytic kernel.
5. `sha256sum -c SHA256SUMS` checks the replay.

## Reading scores

The columns S, K3, A and B describe factorial components. K3 is the convolution count of J at the central reflection. asymmetric marks presence of H. Special-case construction parameters are given in the protocol. truth is the strain variance difference B minus A. Columns v2 through v4 contain exact observed variances and w2 through w4 give integral breadths. estimate is the variance contrast before instrument correction, exact_call its certified sign for L=1 and exact_wide for L=2. The latter also covers L=1 with an additional adjacent size variance budget of 1. Unit codes −1 and +1 denote a determined sign and 0 denotes no certificate.

Suffixes 64, 32 and 16 indicate reciprocal frequencies t=1/k. The log column is a point estimate. The lower and upper columns bound the observed variance contrast before adding the nuisance radius. call and wide give certified signs after expanding the intervals. Point diagnostics ignore nuisance error. In results.txt, a nonzero point decision on a true tie counts as wrong. In compare.txt, entries for unequal contrasts use −1 for disagreement and +1 for agreement, while entries for ties use 1 when the tie is broken.
