"""Exact P1 check using oblique coordinates on the infinite lattice."""
import sympy as sp
t=sp.Symbol('t')
ring=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
zero=(0,0)
def position(site):
    if site not in ring:return site
    i,j=site
    u=(-1)**ring.index(site)*t/3
    return (i-u*(i+2*j), j+u*(2*i+j))

# Tangent = 90-degree rotation divided by sqrt(3), alternating.
pairs=quadratic=quartic=0
for x in sorted({add(i,j) for i in ring for j in ring}|set(ring)):
    if x==zero:continue
    q1=q2=p1=p2=0
    for d in ring:
        y=add(x,d)
        if y==zero:continue
        a,b=[i-j for i,j in zip(position(y),position(x))]
        s=sp.expand(a*a+a*b+b*b)
        pairs+=sp.expand((s-1)**2)/sp.Integer(16)
        q1+=a
        q2+=b
        p1+=a*s
        p2+=b*s
    chi2=sp.expand((q1*p2-q2*p1)**2)*sp.Rational(3,4)
    quadratic+=chi2/2
    quartic+=sp.expand(chi2**2)/4

print('pair difference',pairs)
print('coefficient of negative gamma',quadratic)
print('quartic moment term',quartic)
assert pairs.coeff(t,2)==sp.Rational(9,2)
assert quadratic.coeff(t,2)==81
assert quartic.coeff(t,2)==0
# Direction squared norm is 2, so t^2 coefficient = unit curvature.
for g in (0,sp.Rational(1,18),sp.Rational(1,16)):
    diff=pairs-g*quadratic+quartic
    print(g,diff.coeff(t,2),diff.coeff(t,4))

