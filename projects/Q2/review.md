# Independent station threshold check

The lead saw the question and geometry before the primary results. Run `python3 -B independent.py > independent.txt` in this directory. This reproduces the [two-deletion thresholds](independent.txt) in mm, rigid then affine, using the selected coordinates as given. These separate numerical estimates avoid angular discretization. They do not verify station metadata.

For each six-site subset, whiten by the east and north semiaxes. In the rigid case fix a rotation rate and subtract the corresponding whitened field. Minimizing over translations leaves the radius of the smallest enclosing circle. The determining set consists of either two endpoints of a diameter or the vertices of an acute triangle. Take the maximum over half the pair distances and acute circumradii. The minimized radius is convex in rotation rate because joint distance constraints are convex. For signal S and rotation field V, write R for enclosing radius. The reverse triangle inequality gives R(S−tV)≥|t|R(V)−R(S). Thus |t|≤2R(S)/R(V) suffices. The script performs scalar numerical minimization on that interval.

In the affine case the whitened signals are parallel. Orthogonal projection onto their common direction cannot worsen residuals and preserves the affine family. The reduced problem fits one affine function of two coordinates in maximum norm. The dual maximizes the signal contrast over weights annihilating the constant and both coordinates with sum of absolute values at most one. An extreme solution uses at most four sites, since splitting signs into nonnegative parts leaves four linear constraints including normalization. The script checks rank and computes the null vector for every four-site choice. Take the maximum absolute normalized contrast, then minimize over deletions and convert to slip. The results agree with the registered bounds.

## Supplementary title search

The lead checked the first six Crossref bibliographic titles per query on 2026-12-28 UTC.

- GNSS geodetic network design deformation monitoring station offsets minimax strain dislocation

Candidates included work on [geodetic network configuration](https://doi.org/10.1007/978-3-540-38596-7_17). This additional metadata check leaves priority unresolved.
