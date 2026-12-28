# Exact local displacement check

Before reading the investigator outputs the lead implemented [local.py](local.py) from the registered potential. Run `python3 -B local.py` with SymPy 1.14.0 to reproduce the [coefficients](local.txt).

Use lattice coordinates (i,j) and their squared norm i²+ij+j². Rotation by 90° divided by √3 maps this vector to (−i−2j,2i+j)/3. Move each of the six vacancy neighbors by t times this rotated vector with alternating signs. The direction has squared norm two. For |t|≤0.05 the change in any separation is at most 0.1/√3, so nearest neighbors have unit weight and all farther shells have zero weight. Only sites within graph distance two have changed local terms. Their support does not overlap periodic copies for the registered sizes. Count half a bond at each endpoint. The determinant squared picks up a factor 3/4 from the change of basis.

The exact energy difference begins with (9/2−81γ)t² + (2189/2−324γ)t⁴. The quadratic coefficient equals unit directional curvature by normalization. It changes from 9/2 to −9/16 across the two primary models. At γ=1/18 the fourth-order coefficient along this straight line is 2153/2. This check does not rule out an earlier instability in a different direction or settle nonlinear stability after relaxation.

## Chain check from the extension protocol

The independent script [inertia.py](inertia.py) works on the proposed ring matrix, conditional on the geometric reduction. It uses exact rational arithmetic. With s=1/γ and a=s−12, each ring of sI−ZᵀHZ has diagonal a and edges +3. Leave the two opposite ports and eliminate the interiors of the two length-three paths between them. For a>3 the removed 2×2 blocks are positive definite. The new diagonal is d=a−18a/(a²−9), the within-ring edge is b=54/(a²−9) and the between-ring edge stays −3. The resulting path admits scalar elimination. The [negative pivot counts](inertia.txt) show that the first unstable length is two at s=37/2 and three at s=19, with two unstable directions at length eight for s=19. Run `python3 -B inertia.py`.

An independent limit check uses d−b−3=a−3−18/(a−3). At a=3+3√2 this vanishes. The reduced finite path is positive definite there, since after sign changes its quadratic form is a sum of positive weighted squared differences plus endpoint penalties. For any slightly smaller a, a constant vector after sign changes gives negative energy for sufficiently long paths as the endpoint penalty stays bounded. This yields limiting s=15+3√2.
