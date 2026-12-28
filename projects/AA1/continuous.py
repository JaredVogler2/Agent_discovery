"""Alternation for design, interval checks for both sides of detection."""
from mpmath import mp,iv
mp.dps=55
iv.dps=40
M,I=mp.mpf,iv.mpf
L=M(1)/8
def fit(sign,fixed,d=None):
    def equations(c,A,e,u,v,h):
        n=1+sign*h
        a,b=(80,A) if sign<0 else (A,80)
        def f(x):return c+a*x**n-b*x+e*x*x
        def g(x):return n*a*x**(n-1)-b+2*e*x
        values=[f(x) for x in [L,u,v,M(1)]]
        return [values[i]+values[i+1] for i in range(3)]+(
            [u-M(5)/16,v-M(3)/4] if fixed else [g(u),g(v)])+[
            h-d if d is not None else f(L)-sign*M('.006')]
    return list(mp.findroot(equations,(sign*.07,80.3,-sign*.4,.3,.73,.0048)))
def exact(x):
    return I(mp.nstr(x,32))
def verify(sign,fixed):
    root=fit(sign,fixed)[-1]
    lo=mp.floor(root*10**7-2)/10**7
    hi=lo+M('.0000005')
    c,A,e,u,v,h=fit(sign,fixed,lo)
    a,b=(80,A) if sign<0 else (A,80)
    c,a,b,e=map(exact,[c,a,b,e])
    assert 80<=a<=120 and 80<=b<=120 and abs(c)<20 and abs(e)<5
    n=1+sign*exact(lo)
    def f(x):return c+a*x**n-b*x+e*x*x
    def g(x):return n*a*x**(n-1)-b+2*e*x
    checks=[I(1)/8,I(1)]
    if fixed:checks.extend([I(5)/16,I(3)/4])
    else:
        assert L<u<v<1 and v-u>M('.1')
        for x in (u,v):
            l,r=exact(x-M('1e-12')),exact(x+M('1e-12'))
            assert g(l)*g(r)<0
            checks.append(I([l.a,r.b]))
    assert all(abs(f(x))<I('.006') for x in checks)
    power=1 if sign<0 else 1+hi
    xs=[L,u,v,M(1)]
    rows=[[1,x**power,x*x] for x in xs]
    w=[(-1)**i*mp.det(mp.matrix(rows[:i]+rows[i+1:])) for i in range(4)]
    weights=[exact(sign*z/sum(map(abs,w))) for z in w]
    targets=list(map(exact,xs))
    def dot(fn):return sum(z*fn(t) for z,t in zip(weights,targets))
    def least(t):return min((80*t).a,(120*t).a)
    loss=20*abs(sum(weights))+5*abs(dot(lambda t:t*t))
    lower=least(dot(lambda t:t**(1+sign*exact(hi))))+least(-dot(lambda t:t))-loss
    assert lower>I('.006')*sum(map(abs,weights))
    derivative=dot(lambda t:sign*t**(1+sign*exact(hi))*iv.ln(t))
    assert derivative>I('.56')*(I('.01')-exact(hi))*sum(map(abs,weights))
    print('fixed' if fixed else 'continuous',sign,mp.nstr(lo,9),mp.nstr(hi,9),
          'interior targets',*(mp.nstr(t,32) for t in (u,v)))
for fixed in (False,True):
    for sign in (-1,1):verify(sign,fixed)

