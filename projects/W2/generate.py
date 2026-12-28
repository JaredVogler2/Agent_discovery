"""Parameter table and return comparisons. Units specified in protocol.md."""
import csv
import itertools
from functools import lru_cache
import numpy as np

T = (200, 400, 600)
d, h = 60, 80


@lru_cache(None)
def quad(order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    return nodes*h, weights*h


def readings(alpha, w, lag, v, slope, delay, order):
    u, weights = quad(order)
    t = delay + u + lag
    W = w*w + 4*alpha*t
    weights = weights*(1+slope*u/h)*np.exp(-(v*u)**2/W)/(W*np.sqrt(t))
    return 500 * np.exp(-np.arange(4)[:,None]*d**2/W) @ weights


def row(a,w,l,v,s,t,shift):
    y = readings(a,w,l+shift,v,s,t,96)
    check = readings(a,w,l+shift,v,s,t,192)
    m = y/y[0]
    assert np.max(abs(m - check/check[0])) < 1e-11

    def display(x):
        return (1+t/200)*(x+.1+t/1000)**4

    bits = {}
    for j in (1,2,3):
        left, right = 0.,1.
        target = display(y[j])
        for k in range(1,21):
            mid = (left+right)/2
            if display(mid*y[0]) < target:
                left = mid
            else:
                right = mid
            if k in (12,16,20):
                bits[j,k] = round(left*2**k)
                assert left-1.e-13 <= m[j] <= right+1.e-13
    return [t,shift,*y,*m[1:],*(bits[j,k] for k in (12,16,20) for j in (1,2,3))]


def main():
    cases = list(itertools.product((3,5,8),(25,50),(0,40),(.1,.3,.6),(0,.9,-.9)))
    with open("inputs.csv","w",newline='') as stream:
        out = csv.writer(stream,lineterminator='\n')
        out.writerow('mode case alpha w lag v slope T shift central pitch1 pitch2 pitch3 m1 m2 m3'.split()
                     +[f'left{n}_{j}' for n in (12,16,20) for j in (1,2,3)])
        for mode, entries in [('normal',cases),('shifted',cases),('static',[(0,50,0,.3,0)])]:
            for index, case in enumerate(entries):
                for t in T:
                    out.writerow([mode,index,*case,*row(*case,t,120 if mode=='shifted' and t==600 else 0)])


if __name__ == '__main__':
    main()
