# H2 • Prospective acceleration check, 2026-12-28 UTC

Post-grid exploration. Existing exact primary and continuous cases are regression inputs. New continuous schedules below have not yet been calculated.

For a fixed ending boundary j, starting bins i come from the previous n−1 starts on the doubled list. Write E and R for prefixes of net internal energy at lower gross charge and the room H−L. The score for distinct endpoints is

    a(L_i+L_j) + E[j]−E[i+1] + a min(S,r_i+r_j) − λ max(0,R[j]−R[i+1]−F),

where S=K−sum L, F=sum H−K, r_i=H_i−L_i. Partition starts at R[i+1] < R[j]−F. This changes monotonically as j increases. Within each partition a range maximum over starts with r_i < S−r_j needs a coefficient a times r_i, and a complementary query uses the constant aS instead. Use two segment trees or equivalent. One insert, at most one move and one deletion per start predict O(n log n) exact arithmetic operations and O(n) live storage. Evaluate same-bin candidates separately. This counts operations, not bit complexity or measured speedup.

Compare the new code with the existing primary and continuous labels. Fresh test cases have n in {1,2,3,7,16,31,64,127,256}, parameter z in {0,1,2,3,4} and (a,b) in {(1,1),(9/10,10/9),(19/20,20/19)}. Generate one external positive gross vector U_i=(i²+3z+i z) mod 11 and negative V_i=(a/b)U_((i+1) mod n). Set C_i=1+((2i+z) mod 5), D_i=1+((i+3z) mod 7), A_i=U_i−V_i and T_i=U_i/C_i+V_i/D_i+((i+z) mod 3)/4+1/17. All cases are feasible by construction. Require equality with the quadratic formula in exact fractions and a nonzero maximum at both lossy efficiencies. Report maximum error and counts, excluding infeasible profiles from numerical errors. Any disagreement invalidates the implementation until diagnosed. No timing comparison or data-dependent tuning.
