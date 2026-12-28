"""High precision exact rectangle primitives and alternating masks."""
import csv
from mpmath import mp
mp.dps=80
with open('design.csv') as f:
    opt={k:list(map(mp.mpf,v.split())) for k,v in list(csv.reader(f))[1:]}
w=opt['W'][0]/2
H=opt['H'][0]

def light(d,a=0):
    def p(z):
        r=mp.sqrt(d*d+(z+a)**2)
        return -d*mp.atan(w/r)/r
    return p

def vertical(d,e):
    g=mp.sqrt(d*d+w*w)
    def p(z):
        h=z-e
        r=mp.sqrt(d*d+h*h)
        return w/g*mp.atan(h/g)+h/r*mp.atan(w/r)
    return p

def omega(d,e):
    def p(z):
        h=z-e
        return 2*mp.atan(w*h/(d*mp.sqrt(d*d+w*w+h*h)))
    return p

def gap(p,cuts,top=H):
    return 2*sum((-1)**j*p(c) for j,c in enumerate(cuts))-p(0)+(-1)**len(cuts)*p(top)

def contrast(p,cuts):
    return gap(p,cuts)/(p(H)-p(0))

def match(s):
    funcs=[light(d*s) for d in [1,2,4]]
    def equations(*cuts):
        return tuple(contrast(p,cuts) for p in funcs)
    for guess in [(.35,.8,1.3),(.5,1,1.5),(.23,.55,1.15),(.60,1.12,1.5),(.2,.50,.9)]:
        try:
            cuts=list(mp.findroot(equations,guess,maxsteps=60,tol=mp.mpf('1e-65')))
        except (ValueError,ZeroDivisionError):
            continue
        if 0<cuts[0]<cuts[1]<cuts[2]<H:
            assert max(map(abs,equations(*cuts)))<mp.mpf('1e-55')
            return cuts
    raise ValueError(s)
