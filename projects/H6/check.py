"""Compare analytic H6 formulas with full SciPy PCHIP and 60-step bisection."""
import csv
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import PchipInterpolator as Pchip
from inputs import ROOT,Q,save
from bounds import coefficients,envelope

def inverse(model,age):
    lo=np.full_like(age,-2.)
    hi=np.full_like(age,model.x[-1])
    for _ in range(60):
        m=(lo+hi)*.5
        left=model(m)<age
        lo=np.where(left,m,lo)
        hi=np.where(left,hi,m)
    return (lo+hi)*.5

def phase_scores(depth,q,offsets):
    end=np.array(offsets)[:,None]+q*np.arange(-int(1/q)-2,int(1/q)+3)
    valid=(end>1e-13)&(end<=1+1e-13)
    grid=np.clip(end[valid],0,1)
    scores=np.full_like(end,-np.inf)
    scores[valid]=(depth(grid)-depth(grid-q))/q
    assert valid.any(axis=1).all()
    return scores.max(axis=1)

def apparent(x,t,g,h):
    # Reflect the older intact flank before using its own normalized coordinates.
    for side in ('young','old'):
        if side=='old':
            x=2+g-x[::-1]
            t=2+g+h-t[::-1]
        direct=Pchip(t,x)
        inv=Pchip(x,t)
        for direction in ('direct','inverted'):
            a,c=coefficients(g,h,direction)
            if direction=='direct':
                depth=direct
                rate=direct.derivative()
                gap=g+h
            else:
                depth=lambda z:inverse(inv,z)
                rate=lambda z:1/inv.derivative()(z)
                gap=g
            if h:
                assert (direction=='direct' and 0<c<1) or (direction=='inverted' and 0<c<2)
            v=np.append(np.arange(257)/256,1/3)
            shape=2*v-3*v*v
            predicted=1+c*shape/(1-a*shape)
            error=np.max(abs(rate(v)-predicted))
            assert error<1e-9
            assert np.max(rate(1+gap*np.arange(257)/256))<=1+1e-9
            for width in Q:
                q=float(width)
                lo,hi,offlo,offhi=envelope(g,h,q,direction)
                vals=phase_scores(depth,q,[*list(q*np.arange(256)/256),offlo,offhi])
                grid=vals[:-2]
                assert abs(vals[-2]-lo)<1e-9 and abs(vals[-1]-hi)<1e-9,(g,h,q,direction,side,lo,hi,vals[-2:])
                assert min(vals)>=lo-1e-9 and max(vals)<=hi+1e-9
                assert not h or q==1 or lo>1
                assert q!=1 or abs(lo-1)<1e-9
                for baseline in (lambda z:np.interp(z,t,x),lambda z:np.minimum(z,1+g/2)+np.maximum(0,z-1-g/2-h)):
                    assert max(abs(phase_scores(baseline,q,q*np.arange(256)/256)-1))<1e-9
                yield (g,h,str(width),side,direction,lo,hi,offlo,offhi,vals[-2],vals[-1],
                       grid.min(),grid.max(),max(rate(v)),error)

def perturb(x,t,h,s):
    q=.25
    fit=Pchip(x,t)
    for key,fn in [('linear',lambda z:np.interp(z,t,x)),('direct',Pchip(t,x)),
                   ('inverted',lambda z:inverse(fit,z))]:
        vals=phase_scores(fn,q,q*np.arange(256)/256)
        yield h,s,key,min(vals),max(vals),sum(vals>=1.1-1e-12)

def run():
    exact,noise=[],[]
    with (ROOT/'raw.csv').open() as fp:
        for r in csv.DictReader(fp):
            g,h=float(F(r['g'])),float(F(r['H']))
            x,t=(np.array([float(F(a)) for a in r[f].split()]) for f in ('depths','ages'))
            if r['case']=='exact':
                exact.extend(apparent(x,t,g,h))
            else:
                noise.extend(perturb(x,t,h,r['pattern']))
    save('results.csv','g H q flank method guarantee possible endpoint_low endpoint_high actual_low actual_high grid_min grid_max rate_max rate_error',exact)
    save('errors.csv','H pattern method min max count10',noise)
    print('maximum errors',max(max(abs(r[5]-r[9]),abs(r[6]-r[10])) for r in exact),max(r[-1] for r in exact))
    for w in Q:
        def counts(method):
            rows=[r for r in exact if r[1] and r[2]==str(w) and r[3]=='young' and r[4]==method]
            return [sum(r[i]>=1.1-1e-12 for r in rows) for i in (5,6)]
        print(w,counts('direct'),counts('inverted'))
    idx={(r[0],r[1],r[2]):r for r in exact if r[4]=='direct' and r[3]=='young'}
    winners=[(r[:3],r[5],idx[r[:3]][6]) for r in exact if r[4]=='inverted' and r[3]=='young'
             and r[5]>=1.1-1e-12 and idx[r[:3]][6]<1.1-1e-12]
    print('separations',winners)
    for h,key in product([0,4],['linear','direct','inverted']):
        sub=[r for r in noise if (r[0],r[2])==(h,key)]
        print(h,key,min(r[3] for r in sub),max(r[4] for r in sub),sum(r[5] for r in sub),len(sub)*256)

if __name__=='__main__':
    run()
