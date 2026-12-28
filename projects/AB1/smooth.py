"""C2 limbs, exact root and matching checks, fractional late signal."""
import sympy as sy
from core import emit,mp,fmt

x=sy.symbols('x')
R=sy.Rational
u=x-R(1,2)
knots=[R(i,16) for i in [0,1,3,4,12,13,15,16]]
pairs=list(zip(knots,knots[1:]))


def smooth(t): return t*t*(3-2*t)


def bump(t):
    z=8*t-R(1,2)
    return 16*z*z*(1-z)**2


def integral(curve,power=1):
    total=0
    for f,(l,r) in zip(curve,pairs):
        ant=sy.Poly(f*power,x).integrate()
        total+=ant.eval(r)-ant.eval(l)
    return total


def base():
    f0=[smooth(4*x)]*3+[1]+[smooth(4-4*x)]*3
    w=[0,bump(x),0,0,0,bump(1-x),0]
    a,b=sy.symbols('a b')
    terms=[u*f-v*(a*u+b*u**3) for f,v in zip(f0,w)]
    sol=sy.solve([integral(terms,u**i) for i in [1,3]],[a,b])
    print('coefficients',sol)
    mass=integral(f0)
    return [sy.expand(f/mass) for f in f0],[sy.expand(f.subs(sol)/mass) for f in terms]


def verify(fs):
    # A single interior critical point with opposite outer signs guarantees
    # a positive density everywhere inside. Reject any critical internal knot.
    roots=[]
    first=last=0
    for f,(l,r) in zip(fs,pairs):
        p=sy.Poly(f,x)
        dp=p.diff()
        assert p.eval(l)==first and dp.eval(l)==last
        first,last=p.eval(r),dp.eval(r)
        if r<1 and last==0: return None
        for (a,b),multiplicity in dp.intervals(eps=R(1,10**32),inf=l,sup=r):
            if a==b and a in (0,1): continue
            if multiplicity!=1 or not (l<a<=b<r): return None
            roots.append((a+b)/2)
    assert first==last==0
    if len(roots)!=1: return None
    if not (sy.Poly(fs[0],x).diff().eval(R(1,32))>0 and sy.Poly(fs[-1],x).diff().eval(R(31,32))<0):
        return None
    return roots[0]


def num(v):
    return mp.mpf(int(v.p))/int(v.q)


def flux(curve,y,verify_quad=False):
    h=mp.mpf('.10')
    p=mp.mpf('2.5')
    def part(z,l,r,k):
        return mp.fsum(mp.binomial(k,j)*z**(k-j)*(-1)**j*((z-l)**(p+j+1)-(z-r)**(p+j+1))/(p+j+1)
                       for j in range(k+1))
    g=ref=mp.mpf(0)
    for coeff,(a,b) in zip(curve,pairs):
        l,r=num(a),num(b)
        g+=mp.fsum(c*(part(y+h,l,r,k)-part(y-h,l,r,k)) for k,c in enumerate(reversed(coeff)))/(2*h*p)
        if verify_quad:
            ref+=mp.quad(lambda t:mp.polyval(coeff,t)*((y+h-t)**p-(y-h-t)**p)/(2*h*p),[l,r])
    if verify_quad:
        assert abs(g-ref)<mp.mpf('1e-35')
    return g


def main():
    f,d=base()
    def profiles(e):
        return [[sy.expand(t+sign*e*u) for t,u in zip(f,d)] for sign in (1,-1)]
    eps=R(1,100)
    while any(verify(g) is None for g in profiles(eps)):
        print('rejected',eps)
        eps/=10
    rows,coefs,peaks=[],[],[]
    for e in (eps,eps/100):
        a,b=profiles(e)
        ma,mb=map(verify,(a,b))
        assert ma-mb>R(49,100)
        m=[integral(a,x**k) for k in range(4)]
        assert m==[integral(b,x**k) for k in range(4)] and m[0]==1
        print(e,'moments',m,'modes',sy.N(ma,15),sy.N(mb,15))
        mu=num(m[1])
        V=num(m[2])-mu*mu+mp.mpf('.05')**2/3
        curves=[]
        for sign,g in enumerate([a,b]):
            polys=[sy.Poly(t,x).all_coeffs() for t in g]
            for (l,r),vec in zip(pairs,polys):
                coefs.append([str(e),sign,str(l),str(r),' '.join(map(str,vec))])
            curves.append([[num(c) for c in poly] for poly in polys])
        diff=[]
        for i,y in enumerate(mp.linspace(mp.mpf('4.5'),mp.mpf('6.5'),41)):
            xa,xb=[mu+mp.sqrt(flux(g,y,i%20==0)-V) for g in curves]
            assert min(xa,xb)>mp.mpf('2.10')
            diff.append(abs(xa-xb))
            rows.append([str(e),fmt(y),fmt(xa),fmt(xb),fmt(diff[-1])])
        peaks.append(max(diff))
        print('max separation',mp.nstr(peaks[-1],16))
    assert peaks[1]>0 and 99<peaks[0]/peaks[1]<101
    print('ratio',mp.nstr(peaks[0]/peaks[1],20))
    emit('rounded','epsilon y plus minus difference',rows)
    emit('density','epsilon sign left right descending_coefficients',coefs)


if __name__=='__main__': main()
