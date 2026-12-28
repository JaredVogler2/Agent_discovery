"""Two-band edge reversal, all arithmetic rational."""
from fractions import Fraction as Q
def build(totals,peak):
    first=[a/6 for a in peak]
    rest=[(v-a)/72 for a,v in zip(peak,totals)]
    assert all(a>b>=0 for a,b in zip(first,rest))
    return [first]*6+[rest]*72

def index(rows,x):
    e=sum(2*x*s+8*l for s,l in rows)
    w=[sum(x*s+l for s,l in rows[i:i+6]) for i in range(len(rows)-5)]
    assert w[0]>max(w[1:])
    return e*2*w[0]

A=build([1,Q(3,8)],[Q(1,4),Q(3,8)])
# Keep the exact target peak 3/8. Its large-band remainder is zero.
B=build([1,Q(9,8)],[Q(751,4000),Q(751,8000)])
for t in [1,Q(3,2),2]:
    ratio=index(A,t)/index(B,t)
    print(t,ratio)
    assert ratio==Q(1000,751)*(t+Q(3,2))**2/((t+Q(1,2))*(t+Q(9,2)))
    assert (ratio-1)*(-1 if t==Q(3,2) else 1)>0
