# P1 · Identical bulk phonons can conceal vacancy instability

[Technical note](draft.md) · [Proofs](proof.md) · [Independent review](review.md) · [Search record](sources.md)

Two synthetic triangular-lattice potentials agree on full bulk Hessians and energies and forces at unrelaxed isolated vacancies over a continuum of affine deformations. The first single-vacancy harmonic zero crossing is **γ=1/18**. The critical displacement is supported exactly on six atoms. In every fixed periodic cell studied analytically, N≥6, the critical vacancy remains a strict local minimum modulo translations through quartic order. At γ=1/16 there is a negative direction.

An extension with vacancy spacing (2,1) in triangular indices finds a separate instability at γ=1/19 for a chain of three vacancies, even though the isolated site and the corresponding pair are stable. Results are limited to the stated synthetic models and geometries. No empirical material, device or patentability claim.

## Registrations and replay

- [Single vacancy](protocol.md), 6a645d2.
- [Open chains](chains.md), 84921bd, after the single-vacancy test.
- [Relaxation at the isolated threshold](relaxation.md), c1c1c1f, after the straight-path calculation.

Use a disposable copy in this directory. Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, threadpoolctl 3.6.0 and SymPy 1.14.0. Keep assertions enabled. All lattice inputs are defined in the protocols. The nonaffine controls use NumPy PCG64 seed 1407. Eigensolvers use explicit starting vectors and one BLAS thread. Numerical roundoff can vary by implementation.

~~~sh
python3 -B differentiate.py
python3 -B test.py > results.txt
python3 -B local.py > local.txt
python3 -B chains.py > chains.txt
python3 -B inertia.py > inertia.txt
python3 -B relaxation.py > relaxation.txt
python3 -B interp.py
python3 -B figure.py
~~~

## Evidence guide

- [lattice.py](lattice.py) defines coordinates, the linear stretch operator, moment Jacobian and shell displacements. [Direct differentiation](differentiate.py) uses second-order automatic differentiation on periodic images. In [derivatives.csv](derivatives.csv) an affine vacancy Hessian difference is a measured contrast, while symmetry and formula rows report errors. The bulk Hessian difference should vanish.
- [test.py](test.py) writes [matrix checks](checks.csv), [finite-displacement curvatures](deriv2.csv), [inertia across parameters](spectra.csv), [localization statistics](localization.csv), [normalized displacement fields](modes.csv) and [summary](results.txt). Membership in shells is by shortest triangular graph distance before removal. Radius is in graph steps, not Cartesian distance. Overlap is squared. Energies and lengths are dimensionless.
- [chains.py](chains.py) writes [geometry checks](geometry.csv), [pair differentiation](paired.csv), [inertia and trial directions](inertia.csv), [growth of the reduced eigenvalue](chain.csv) and [summary](chains.txt). Empty entries indicate a full diagonalization or identity check outside its registered range. [Exact elimination](inertia.py) reproduces [negative counts](inertia.txt) independently of floating point, conditional on the reduced matrix.
- [local.py](local.py) verifies the [straight path](local.txt). [relaxation.py](relaxation.py) computes the [patch minimum](relaxation.txt) and [trial energies](relaxation.csv). [interp.py](interp.py) verifies the quadratic by independent polynomial interpolation. See the [review](review.md) for scope.
- [Figure source](figure.py) and [SVG](figure.svg). No third-party code, datasets or potential files are distributed. The [source log](sources.md) records a patent-search access gap.

The [uniform estimate](uniform.md) uses a [registered extension](uniform-plan.md). Run `python3 -B rigid.py` with SymPy. [Output](rigid.txt) gives site count, bond count, rank and kernel dimension.
