"""Exact fourth coefficient on the symmetry-reduced patch, and finite-cell controls."""
import sympy as sp
from itertools import product
from lattice import B,geometry,steps,np,write
from test import energy

A,B3,C=variables=sp.symbols('a b c')
t=sp.Symbol('t')
gamma=sp.Rational(1,18)
ring=list(map(tuple,steps.tolist()))
def norm2(i,j):return i*i+i*j+j*j
def zone(s):return norm2(*s) in [1,3,4]

def disp(site):
    i,j=site
    f={1:A,3:B3,4:C}.get(norm2(i,j),0)
    u=(-1)**ring.index(site)*t/3 if site in ring else 0
    return f*i*t**2-u*(i+2*j),f*j*t**2+u*(2*i+j)

def polynomial():
    inside=outside=moment=0
    for i,j in filter(zone,product(range(-2,3),repeat=2)):
        h,k=disp((i,j))
        qx=qy=px=py=0
        for a,b in ring:
            end=i+a,j+b
            if end==(0,0):continue
            g,l=disp(end)
            x,y=a+g-h,b+l-k
            s=sp.expand(norm2(x,y))
            qx+=x
            qy+=y
            px+=s*x
            py+=s*y
            value=(s.coeff(t,2)**2+2*s.coeff(t,1)*s.coeff(t,3))/8
            if zone(end):inside+=value/2
            else:outside+=value
        chi=sp.expand(qx*py-qy*px)
        assert chi.coeff(t,0)==0
        u,v,w=[chi.coeff(t,j) for j in (1,2,3)]
        moment+=-gamma*sp.Rational(3,8)*(v*v+2*u*w)+sp.Rational(9,64)*u**4
    return [sp.expand(z) for z in [inside,outside,moment]]

def numerical(minimum,trial):
    rows=[]
    for n in [6,8,12]:
        pts,nbr,shell=geometry(n)
        for h in [.02,.01,.005]:
            changes=[]
            for z in [-h,h]:
                u=np.zeros((len(pts),2))
                for ix,point in enumerate(pts):
                    site=tuple(map(int,(point+n//2)%n-n//2))
                    if zone(site):
                        u[ix]=[float(sp.sympify(v).subs(minimum).subs(t,z)) for v in disp(site)]
                changes.append(energy(nbr,u@B,float(gamma))-energy(nbr,u*0,float(gamma)))
            observed=sum(changes)/(2*h**4)
            error=abs(observed/float(trial)-1)
            rows.append([n,h,*changes,observed,float(trial),error])
            if h==.005:assert error<.01
    write('relaxation','n amplitude minus plus observed trial rel_error',rows)

def main():
    inside,outside,moment=polynomial()
    for key,value in [('inner',inside),('outer',outside),('moment',moment)]:print(key,value)
    g=sp.expand(inside+moment)
    zero=dict.fromkeys(variables,0)
    assert g.subs(zero)==sp.Rational(2153,2) and outside.subs(zero)==0
    H=sp.hessian(g,variables)
    assert not H.free_symbols
    minors=[H[:i,:i].det() for i in range(1,4)]
    print('matrix',H,'leading minors',minors)
    assert min(minors)>0
    w=sp.solve([g.diff(v) for v in variables],variables,dict=True)[0]
    lower=g.subs(w)
    trial=lower+outside.subs(w)
    print('local minimizer',w)
    print('lower',lower,float(lower),'trial',trial,float(trial))
    numerical(w,trial)

if __name__=='__main__':main()
