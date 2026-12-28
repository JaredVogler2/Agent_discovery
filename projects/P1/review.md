# Exact local displacement check

Before reading the investigator outputs the lead implemented [local.py](local.py) from the registered potential. Run `python3 -B local.py` with SymPy 1.14.0 to reproduce the [coefficients](local.txt).

Use lattice coordinates (i,j) and their squared norm i²+ij+j². Rotation by 90° divided by √3 maps this vector to (−i−2j,2i+j)/3. Move each of the six vacancy neighbors by t times this rotated vector with alternating signs. The direction has squared norm two. For |t|≤0.05 the change in any separation is at most 0.1/√3, so nearest neighbors have unit weight and all farther shells have zero weight. Only sites within graph distance two have changed local terms. Their support does not overlap periodic copies for the registered sizes. Count half a bond at each endpoint. The determinant squared picks up a factor 3/4 from the change of basis.

The exact energy difference begins with (9/2−81γ)t² + (2189/2−324γ)t⁴. The quadratic coefficient equals unit directional curvature by normalization. It changes from 9/2 to −9/16 across the two primary models. At γ=1/18 the fourth-order coefficient along this straight line is 2153/2. This check does not rule out an earlier instability in a different direction or settle nonlinear stability after relaxation.
