"""Count unstable directions of the proposed chain matrix by rational pivots."""
from fractions import Fraction as F

# For inverse coefficient s use sI - Z^T H Z. Remove the two paths
# with two internal nodes apiece between opposite vertices of each ring.
for s in [F(37,2),F(19)]:
    a=s-12
    assert a>3
    diag=a-18*a/(a*a-9)
    off=54/(a*a-9)
    # Schur matrix has off-diagonal +54/(a^2-9) within a ring and
    # -3 between rings. Eliminate the first ring from its free end.
    print('inverse',s,'diagonal',diag,'within',off)
    first=diag
    negative=0
    for k in range(1,13):
        last=diag-off**2/first
        assert first and last
        negative+=(first<0)+(last<0)
        print(k,negative,'last pivot sign',1 if last>0 else -1)
        first=diag-9/last
