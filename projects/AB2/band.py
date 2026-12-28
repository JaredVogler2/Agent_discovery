"""Rational enclosures. Both error and the wave number amplitude grow with p(m)
or decrease with p(m), so evaluating both endpoints suffices."""
from solve import Q,S,pivot,beta,rho,x,factor,csv
from math import isqrt

def show(lo,hi):
    unit=10**12
    a,b=(lo*unit).__floor__(),(hi*unit).__ceil__()
    return ' '.join(('-' if i<0 else '')+f'{abs(i)//unit}.{abs(i)%unit:012}' for i in (a,b))

for l,h,left,right in [(575,605,0,1),(450,650,5,10),(405,700,10,250)]:
    L,H=Q(l),Q(h)
    z=L**-2+1/(L*H)+H**-2
    unit=10**40
    t=isqrt(int(3*unit**2/z))
    m0,m1=Q(t,unit),Q(t+1,unit)
    assert L<m0<m1<H and m0**2<=3/z<m1**2
    p=L**-1-1/(z*L**3)
    assert p==H**-1-1/(z*H**3) and p>0
    def candidate(m):
        peak=2/(3*m)
        eps=(peak-p)/(2*(peak+p))
        A=2/(peak+p)
        v=-A/(z*factor*pivot**2)
        u=A/factor+v
        return eps,u,v,abs(v)/(2*S-u)
    bounds=[sorted(pair) for pair in zip(candidate(m0),candidate(m1))]
    print(l,h,'m',show(m0,m1))
    for name,(a,b) in zip(['error','D','v','abs_b'],bounds):
        print(name,show(a,b))
    (a,b),(u,U),(v,V),(s,B)=bounds
    assert 0<u<=U<S and -v<=beta*(2*S-U) and 0<s<=B<=beta
    print('bracket',left,right, Q(left,1000)<a and b<=Q(right,1000))
n=0
assert -1<x(Q(700))<x(Q(405))<2
with open('cases.csv') as f:
    for r in csv.DictReader(f):
        if r['family'] in ('base','extra','reference'):
            u=2*Q(r['epsilon'])*pivot/factor
            cap=min(2*rho,u/int(r['value'])) if r['family']=='reference' else 2*rho
            d=(u+S*cap)/(1-rho+cap)
            assert 0<d<=S and u/2<=beta*(2*S-d) and d==Q(r['zero'])
            n+=1
print('tangent checks',n)
