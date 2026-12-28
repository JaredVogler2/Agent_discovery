"""Independent branch dispatch LP and closed-form P3 tests."""
import csv
from functools import lru_cache
from itertools import product
import numpy as np
from scipy.optimize import linprog

DAY = np.array([.10,.25,.45,.65,.80,.95,.95,.80,.65,.45,.25,.10])
H = 12


def formula(ratings,G,w):
    A,D,B,C,R,E = ratings
    P = D*DAY
    Y = np.minimum(G,P)
    rate = np.minimum(C,np.minimum(w*P,w*P+(1-w)*np.minimum(A,P)-Y))
    return min(E,H*min(G,R), np.maximum(0.,rate).sum())


def dispatch(ratings,G,branches):
    A,D,B,C,R,E = ratings
    M = max(B,C,R)
    arrays = np.array([(w,r) for w,r in branches if w>1e-12])
    w,r = arrays.T
    assert abs(sum(w)-1)<1e-9 and abs(w@r-M/A)<1e-9
    share = w*r*A/M
    # Power and energy in units of A. Variables are hourly PV exports followed
    # by hourly branch charges. An even night schedule can export each charge.
    n = len(w)
    t = len(DAY)
    I = np.eye(n*t)
    batt = np.repeat(np.eye(n),t,axis=1)
    hourly = np.tile(np.eye(t),n)
    eq = np.hstack((hourly,0*hourly))
    y = np.minimum(DAY*D/A,G/A)
    mat = np.vstack((np.hstack((I,I)),np.hstack((0*batt,batt)),
                     np.r_[np.zeros(n*t),np.ones(n*t)]))
    rhs = np.r_[np.outer(w,DAY*D/A).ravel(),share*min(E,H*R)/A,H*G/A]
    cap = np.repeat(np.r_[w,C*share/A],t)
    obj = np.r_[np.zeros(n*t),-np.ones(n*t)]
    fit = linprog(obj,A_ub=mat,b_ub=rhs,A_eq=eq,b_eq=y,
                  bounds=list(zip(np.zeros(2*n*t),cap)), method='highs',
                  options={'primal_feasibility_tolerance':1e-9,
                           'dual_feasibility_tolerance':1e-9})
    assert fit.success,fit.message
    assert max(np.max(abs(eq@fit.x-y)),np.max(mat@fit.x-rhs),
               np.max(fit.x-cap),-np.min(fit.x))<=1e-7
    return -fit.fun*A


@lru_cache(None)
def limits(ratings,G):
    A,D,B,C,R,E = ratings
    rho = max(B,C,R)/A
    assert 0<rho<=1 and 0<G<=A
    lower, upper = (formula(ratings,G,w) for w in (rho,1.))
    floor = rho/2
    occupied = (rho-floor)/(1-floor)
    partial = dispatch(ratings,G,[(occupied,1),(1-occupied,floor)])
    exact = [dispatch(ratings,G,[(rho,1),(1-rho,0)]),dispatch(ratings,G,[(1,rho)])]
    err = max(abs(lower-exact[0]),abs(upper-exact[1]),0.,
              rho*upper-lower,lower-partial,partial-upper)
    assert err <= 1e-7*max(1,A)
    return lower, partial, upper, err


def synthetic():
    with open('synthetic.csv','w') as f:
        out=csv.writer(f)
        out.writerow('r1 r2 r3 D_over_A G_over_A charge discharge energy low dispatch positive_low positive_dispatch high error'.split())
        for r in product([0,.25,.5,.75,1],repeat=3):
            M = sum(a*d for a,d in zip([1,2,3],r))
            if not M:
                continue
            w = (1/6,2/6,3/6)
            for d,g,(c,v,e) in product([1,1.3,2],[.6,.8,1],[(1,1,4),(.5,.75,1.25)]):
                ratings = (6,6*d,M,c*M,v*M,e*M)
                G = 6*g
                low,pos,hi,err = limits(ratings,G)
                actual = dispatch(ratings,G,zip(w,r))
                spread = dispatch(ratings,G,zip(w,[(a+M/6)/2 for a in r]))
                err = max(err,low-actual,actual-hi,pos-spread,spread-hi)
                assert err <= 6e-7
                out.writerow([*r,d,g,c,v,e,low,actual,pos,spread,hi,err])


def records():
    with open('ratings.csv') as f, open('scenarios.csv','w') as dest:
        out=csv.writer(dest)
        out.writerow('year plant coupling cap_fraction rho low positive_low high relative_gap positive_gap error'.split())
        for row in csv.DictReader(f):
            ratings = tuple(float(row[k]) for k in 'ADBCRE')
            A,D,B,C,R,E = ratings
            rho = max(B,C,R)/A
            for g in (1.,.8,.6):
                low,pos,hi,err = limits(ratings,g*A)
                rel = lambda x:(hi-x)/hi if hi>1e-9 else ''
                out.writerow([row['year'],row['plant'],row['coupling'],g,rho,low,pos,hi,rel(low),rel(pos),err])


if __name__=='__main__':
    synthetic()
    records()
