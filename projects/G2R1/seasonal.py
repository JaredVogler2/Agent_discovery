"""Seasonal optimization, normalized to a unit-amplitude orbit."""
from math import pi,sin,sqrt
from fractions import Fraction as F
import csv
from formula import robust


def projected(h,e):
    M=pi*float(h)
    if not e:
        return 2*sin(M)
    lo,hi=0.,pi
    while hi-lo>1e-13:
        E=(lo+hi)/2
        if E-e*sin(E)<M:
            lo=E
        else:
            hi=E
    return 2*sqrt(1-e*e)*sin((lo+hi)/2)


def info(Y,k,h,e):
    return float(robust(Y,k,h))*projected(h,e)**2


def winner(Y,k,e):
    half=F(1,2)
    choices=[F(d,365) for d in range(120,183)]+[half]
    scores={h:info(Y,k,h,e) for h in choices}
    best=max(scores.values())
    h=min(t for t,score in scores.items() if best-score<=1e-10)
    return h,scores[half],scores[h],scores[h]/scores[half]-1


def cases():
    for Y in range(2,13):
        for k in sorted({0,1,Y-1}):
            h,ref,win,gain=winner(Y,k,0.)
            j,eref,ewin,egain=winner(Y,k,.0167)
            held=info(Y,k,h,.0167)
            yield Y,k,float(h*365),ref,win,gain,float(j*365),eref,ewin,egain,held,held/eref-1


if __name__=='__main__':
    rows=list(cases())
    with open('seasonal.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('Y k days half optimum gain eccentric_days eccentric_half eccentric_optimum eccentric_gain held_info held_gain'.split())
        out.writerows(rows)
    eligible=[r for r in rows if r[1]>0]
    print('Designs',len(rows),'with loss',len(eligible),'gains above 1%',sum(r[5]>.01 for r in eligible))
    print('Largest circular relative gain with loss',max(eligible,key=lambda r:r[5]))
    print('Minimum eccentric relative gain at circular choice',min(r[-1] for r in rows))
    assert max(r[5] for r in eligible)>.01
