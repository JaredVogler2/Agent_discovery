"""Exact rational identities for the B4 supremum. No sampling."""
import sympy as s
r,c=s.symbols('r c',positive=True)
D=(1+r)*(1+2*r-c)
X=-(r-c)*D.subs(r,-r)
Y=-X.subs(r,-r)
E=D*D.subs(r,-r)
v=(r-c)/(1+r)
raw=-v*(c+v**2)/(1-v**2)
assert s.cancel(raw-(c+r**2)*X/E)==0
a,b=(c+r**2)*X/E,(c+r**2)*Y/E
power=a**2+b**2
new=(a+r/2)**2+(b+r/2)**2+c/2
upper=1+(1-c)**2/(4*c**3)
P=s.cancel((upper*power-new)*4*c**3*E**2/(c+r**2))
assert s.cancel(P.subs(r,0))==0
assert s.cancel((new/power-upper).subs(r,0))==0
assert s.Poly(P,r).degree()==8
for j in range(1,9):
    f=P.expand().coeff(r,j)
    if j%2:
        assert f==0
        continue
    if j==2:f=s.cancel(f/c)
    L=sum(min(0,w)/s.Integer(20)**k for (k,),w in s.Poly(f,c).terms() if k>0)+f.subs(c,0)
    assert L>0
    print(j,f,L)
print('sympy',s.__version__)
