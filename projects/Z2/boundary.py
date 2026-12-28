"""High precision checks in the original coordinates."""
from mpmath import mp

mp.dps = 70
rho = mp.mpf(1)/2
x = [mp.mpf(1), mp.j, mp.mpf(-1)]


def curve(a, b, c):
    d = (c+a)/(1+a*c)
    q = 1-a*d
    assert abs(b) <= rho and abs(d) <= rho and q != 0
    return [q*(1+b*z)/(1+d*(z-a)/(1-a*z)) for z in x]


def gap(p, q):
    return max(abs(i-j) for i,j in zip(p,q))


for a, offsets in [(mp.mpf(0),[0,rho]),(mp.mpf(3)/5,[-rho,-mp.mpf(1)/3])]:
    g = gap(*(curve(a,b,b) for b in offsets))
    assert g < mp.mpf('1e-60')
    print('collision verified at',a, 'with b =', *offsets)
print('n t wheel_gap output_gap previous_over_current')
prev = None
for n in range(5,19):
    t = mp.mpf(2)**-n
    u,v = 4*t*t-rho, -4*t*t-rho
    g = gap(*(curve(mp.mpf(4)/5, u+d, v+d) for d in (mp.j*t,-mp.j*t)))
    ratio = prev/g if prev else mp.nan
    print(n, *(mp.nstr(i,15) for i in (t,2*t,g,ratio)))
    prev = g
assert abs(ratio/8-1) < .01
