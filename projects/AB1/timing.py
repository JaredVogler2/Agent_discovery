"""Independent quadrature of the layer convolution and exposure."""
from core import exact,mp,gaps,orders,witness,emit,fmt,Q
from math import comb

nodes,weights=mp.gauss_quadrature(4,'legendre')


def integrate(f,a,b):
    return (b-a)/2*mp.fsum(w*f((a+b+(b-a)*z)/2) for z,w in zip(nodes,weights))


def direct(P,x,h,n,s):
    def intensity(t):
        level=mp.mpf(0)
        total=mp.mpf(0)
        for j,(start,m) in enumerate(P):
            level+=m
            end=P[j+1][0] if j+1<len(P) else t
            total+=level*integrate(lambda u:s*n*u**(n-1),t-end,t-start)
        return total
    return integrate(intensity,x-h,x+h)/(2*h) if h else intensity(x)


def moment_flux(P,x,h,n,s):
    return s*mp.fsum(p*comb(n,k)*(x-t)**(n-k)*h**k/(k+1)
                     for k in range(0,n+1,2) for t,p in P)


def crossing(P,y,h1,h2,n):
    signal=moment_flux(P,y,h2,n,mp.mpf(2 if n==2 else '.5'))
    m=mp.fsum(t*p for t,p in P)
    v=mp.fsum((t-m)**2*p for t,p in P)
    return m+mp.sqrt(signal-v-h1*h1/3),signal


def main():
    obs=[]
    for n in orders:
        for d in gaps:
            worlds=[[(exact(x),exact(p)) for x,p in W] for W in witness(n,d)]
            for i,j in [(0,0),(5,10),(10,5)]:
                h1,h2=mp.mpf(i)/100,mp.mpf(j)/100
                s=mp.mpf(2 if n==2 else '.5')
                for y in mp.linspace(mp.mpf('4.5'),mp.mpf('6.5'),2*n-1):
                    x,signal=crossing(worlds[0],y,h1,h2,n)
                    assert x>mp.mpf('2.1')
                    err=mp.mpf(0)
                    for P in worlds:
                        a=direct(P,x,h1,2,1)
                        b=direct(P,y,h2,n,s)
                        err=max(err,abs(a-signal),abs(b-signal),abs(a-b),
                                abs(mp.log1p(a)-mp.log1p(b)))
                    assert err<mp.mpf('1e-30')
                    obs.append([n,str(d),fmt(h1),fmt(h2),fmt(y),fmt(x),fmt(signal),fmt(err)])
    emit('crossings','n d h1 h2 y x signal max_error',obs)
    rows=[]
    for d in [Q(1,10),Q(1,5),Q(1,3)]:
        P,R=[[(exact(x),exact(p)) for x,p in W] for W in witness(2,d)]
        out=[]
        for y in mp.linspace(mp.mpf('4.5'),mp.mpf('6.5'),5):
            x,z=[crossing(W,y,mp.mpf('.05'),mp.mpf('.10'),3)[0] for W in (P,R)]
            rows.append([str(d),fmt(y),fmt(x),fmt(z),fmt(abs(x-z)/2)])
            out.append(abs(x-z)/2)
        print('d',d,'eta',mp.nstr(P[0][1],12),'required timing budget',mp.nstr(max(out),12))
    emit('jitter','d y first second half_gap',rows)


if __name__=='__main__':main()
