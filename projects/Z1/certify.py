"""Integer path audit and outward bounds for relative-coordinate ambiguity."""
from design import save,pairs,exponents
from fractions import Fraction as F
from math import isqrt

def atan(q):
    v=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(20))
    return v,v+F(1,41*q**41)
a,b=atan(5)
c,d=atan(239)
P,Q=F('3.14159265358979323846264338'),F('3.14159265358979323846264339')
assert P<16*a-4*d<16*b-4*c<Q
S=10**28
T=F(isqrt(2*S*S),S)
U=T+F(1,S)
assert T*T<2<U*U

def check_path(p,q):
    assert abs(p*p-2*q*q)==1
    i=j=0
    for _ in range(p+q):
        if j==p or (i<q and 2*i*i<=j*j):
            i+=1
        else:
            j+=1
        # -1 <= i*sqrt(2)-j <= sqrt(2)
        assert (j<=1 or 2*i*i>=(j-1)**2) and (i<=1 or 2*(i-1)**2<=j*j)
    assert (i,j)==(q,p)
    return [p,q,p+q,2*q*q-p*p]

def quantities(p,q,eps):
    # Upper bounds on column norm sum and the distance to a residue.
    L=p+q
    h=1/(p+q*T)
    inv=p+q*U
    slope=2*(L+1)*eps*inv+h
    dist=F(1,2*q)+h
    assert dist<=F(1,q)
    travel=eps/T+2*(L+1)*eps
    amp=min(1/(4*Q*Q*q*q),eps/(2*Q*h))
    rough=min(1/(4*Q*q),eps/(2*Q*h))
    return dict(q=q,J=slope,dist=dist,travel=travel,amp=amp,
                A=4*P*q*amp,M=T*amp,rough=rough,Ar=4*P*q*rough,Mr=T*rough)

def fmt(v,upper=False):
    m=10**18
    n=-((-v*m)//1) if upper else (v*m)//1
    return f'{n//m}.{n%m:018d}'

def optimize():
    rows=[]
    examples=[]
    for j in exponents:
        eps=F(1,10**j)
        data=[quantities(p,q,eps) for p,q in pairs()]
        for label,suffix,amp in [('smooth','','amp'),('rough','r','rough')]:
            top=min(data,key=lambda r:r['J'])
            J=min(1,top['J']) if not suffix else 1
            travel,q=min((r['travel']+J*r['dist'],r['q']) for r in data)
            assert travel>0
            for measure,ub,up_q in [('A',J,top['q'] if not suffix else ''),('M',travel,q)]:
                best=max(data,key=lambda r:r[measure+suffix])
                lb=best[measure+suffix]
                assert 0<lb<=ub
                rows.append([j,label,measure,fmt(lb),fmt(ub,True),best['q'],up_q])
                examples.append([j,label,measure,best['q'],best[amp]])
    save('bounds','j class measure lower upper ripple_q upper_q',rows)
    save('examples','j class measure q amplitude',examples)

if __name__=='__main__':
    save('paths','p q steps sign',[check_path(p,q) for p,q in pairs()])
    optimize()
