"""Rational checks for the direct last-block argument. No numerical optimizer."""
from fractions import Fraction as F

def B(q):return (1+q*q/10)**2

def f(q):return q**3+10*q-F(25,2)

x,y=F(1),F(6,5)
for _ in range(50):
    m=(x+y)/2
    if f(m)>0:y=m
    else:x=m
assert f(x)<0<f(y)
for V in map(F,['1.5','2.5','4']):
    maxima=[]
    for endpoint in (True,False):
        l,r=(F(21,20),)*2 if endpoint else (x,y)
        if endpoint:
            low=high=V+F(27,20)-B(l)
        else:
            low=V+F(7,20)+l/2-B(r)
            high=V+F(7,20)+r/2-B(l)
        prior_min=(low-r)/3
        prior_max=(high-l)/3
        assert 0<=prior_min<=prior_max<=F(3,2) and r<=F(3,2)
        assert min(V,V+F(3,10)-3*prior_max)>=B(prior_max)
        if not endpoint:assert F(1,10)<l<=r<2
        maxima.append((low,high))
    lo=maxima[0][0]-maxima[1][1]
    hi=maxima[0][1]-maxima[1][0]
    assert F('0.47394411220')<lo<=hi<F('0.47394411221')
    print(float(V),'last rates',1.05,float(x),'volumes',*[float(z[0]) for z in maxima],'gap',float(lo),float(hi))
