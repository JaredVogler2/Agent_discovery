"""Locate the inactive intervals by arc lengths, then verify optimal radii."""
from geometry import shapes
from boundary import Arc,dual
from circle import direct
from compute import save
from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np

def measure(shape,e=.02):
    arcs=[]
    for start,sig in [(0,1),(180,-1)]:
        a,b=shape.theta[start],shape.theta[start+180]
        length=lambda t:quad(lambda z:abs(shape.curve(z)[1]),a,t,epsabs=2e-13,epsrel=2e-13)[0]
        L=length(b)
        t=lambda s:brentq(lambda z:length(z)-s,a,b)
        d=L/2+e
        y=lambda s:sig*shape.curve(t(s))[0].imag
        f=lambda s:y(s)-y(s+d)
        if f(0)>=0 or f(L-d)<=0:return []
        x=brentq(f,0,L-d)
        c=y(x)
        assert min(y(x)-y(0),y(x+d)-y(L))>0
        assert x<length(shape.theta[start+90])<x+d
        row=dict(start=start,length=L,c=sig*c,first_crossing=x,second_crossing=x+d,
                 left_s=2*x,right_s=2*x+2*e)
        for offset,tag in [(-.02,'before'),(0,'left'),(e,'center'),(2*e,'right'),(2*e+.02,'after')]:
            angle=t(2*x+offset)
            row[tag+'_theta']=angle
            row[tag+'_degrees']=np.degrees(angle+np.angle(1+shape.n*shape.c*np.exp(1j*(shape.n-1)*angle)))
        arcs.append(row)
    assert arcs[0]['c']>arcs[1]['c']
    return arcs

if __name__=='__main__':
    rows=[]
    for i,s in shapes():
        arcs=measure(s)
        if not arcs:
            print('not covered by sufficient conditions',i)
            continue
        base=dual([Arc(s,k,k+180,65536) for k in (0,180)],.02)
        for r in arcs:
            for k in ['before','left','center','right','after']:
                r[k+'_gain']=base-direct(s,r[k+'_theta'],.02)
            rows.append(dict(id=i,baseline=base,**r))
    save('inactive',rows)
    diff=max(abs(r[k+'_gain']) for r in rows for k in ['left','center','right'])
    outside=min(r[k+'_gain'] for r in rows for k in ['before','after'])
    print('covered arcs',len(rows),'max inside deviation',diff,'min outside gain',outside)
    print('max absolute center offset from side in degrees',max(abs(r['center_degrees']-r['start']-90) for r in rows))
    assert diff<=1e-7 and outside>1e-7
