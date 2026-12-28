"""AB2. Exhaustive rational projection of each fringe branch."""
import csv
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor

with open('design.csv') as stream:
    options = dict(list(csv.reader(stream))[1:])
S, pivot, factor, rho, beta = (Q(options[i]) for i in ('S','pivot','factor','rho','beta'))
def x(w):
    return (pivot/w)**2 - 1

def eliminate(rows):
    """Eliminate last variable. Last column holds RHS."""
    sides = {-1:[], 1:[]}
    out = set()
    for *a, c, rhs in rows:
        if not c:
            out.add((*a,rhs))
        else:
            sides[1 if c>0 else -1].append(tuple(Q(z)/abs(c) for z in (*a,rhs)))
    for down, up in product(*sides.values()):
        out.add(tuple(i+j for i,j in zip(down,up)))
    return out

def interval(rows, *known):
    lo, hi = [], []
    for *a,c,rhs in rows:
        rest = rhs-sum(i*j for i,j in zip(a,known,strict=True))
        if c>0:
            hi.append(Q(rest)/c)
        elif c<0:
            lo.append(Q(rest)/c)
        elif rest<0:
            return
    if max(lo)<=min(hi):
        return max(lo),min(hi)

def solve(colors, e, ref, p, b):
    t = 2*e
    assert factor*ref*2*p/pivot < 1-t
    r = min(2*p,t*pivot/(factor*ref)) if ref else 2*p
    assert colors[1] == pivot
    for k0 in range(ceil(-S*r*factor/pivot-t),floor(S*(1+p)*factor/pivot+t)+1):
        l = max(-S*r,pivot*(k0-t)/factor)
        h = min(S*(1+p),pivot*(k0+t)/factor)
        def orders(w):
            if w==pivot:
                return [k0]
            width = abs(x(w))*2*S*b
            return range(ceil((l-width)*factor/w-t),floor((h+width)*factor/w+t)+1)
        for ks in product(*map(orders,colors)):
            rows = [(1,0,0,S),(-1,0,0,0),(0,1,0,h),(0,-1,0,-l),
                    (r-1-p,1,0,S*r),(1-p+r,-1,0,S*r),(b,0,1,2*S*b),(b,0,-1,2*S*b)]
            for k,w in zip(ks,colors):
                if w!=pivot:
                    rows.extend((0,j,j*x(w),(j*k+t)*w/factor) for j in (-1,1))
            uv = eliminate(rows)
            bounds = interval(eliminate(uv))
            if not bounds:
                continue
            low,d = bounds
            u = interval(uv,d)[0]
            v = interval(rows,d,u)[0]
            width = p*d+(S-d)*r
            z = (u-d)/width if width else Q(0)
            a1,a2 = 1+(p-r)*z,1+p*z
            b2 = v/(2*S-d)
            assert 0<=low<=d<=S and max(abs(a1-1),abs(a2-1))<=p and abs(b2)<=b
            assert abs(factor*ref*(a1-a2)/pivot)<=t
            for k,w in zip(ks,colors):
                y2 = factor*S*(a2+b2*x(w))/w
                y1 = factor*(S-d)*(a1-b2*x(w))/w
                assert abs(y2-y1-k)<=t
            yield ks,low,d,u,v,a1,a2,-b2,b2

def designs(triad):
    base = list(map(Q,options[triad].split()))
    start,stop,step = map(int,options['extra_range_step'].split())
    for label,p,b in [('base',rho,beta),('exact',0,0),('scale',rho,0),('slope',0,beta)]:
        yield label,0,base,0,p,b
    for w in range(start,stop+1,step):
        if w not in base:
            yield 'extra',w,base+[Q(w)],0,rho,beta
    for ref in map(int,options['reference'].split()):
        yield 'reference',ref,base,ref,rho,beta

def main():
    with open('cases.csv','w') as cs,open('branches.csv','w') as bs:
        cases,branches = csv.writer(cs,lineterminator='\n'),csv.writer(bs,lineterminator='\n')
        cases.writerow('id triad epsilon family value D D_decimal zero count'.split())
        branches.writerow('id orders lower upper u v a1 a2 b1 b2'.split())
        idx = 0
        for eps,triad in product(options['epsilon'].split(),('close','spread')):
            record = {}
            print(eps,triad)
            for label,value,colors,ref,p,b in designs(triad):
                idx+=1
                feasible = {}
                for ks,*witness in solve(colors,Q(eps),ref,p,b):
                    branches.writerow([idx,' '.join(map(str,ks)),*witness])
                    feasible[ks] = witness[1]
                zero = feasible[(0,)*len(colors)]
                best = max(feasible.values())
                cases.writerow([idx,triad,eps,label,value,best,float(best),zero,len(feasible)])
                record.setdefault(label,{})[value] = best
            opt = {}
            for family,by_val in record.items():
                opt[family] = min(by_val.values())
                ties = [v for v,d in by_val.items() if d==opt[family]]
                print(family,round(float(opt[family]),10),len(ties),*ties)
            print('reference - extra',float(opt['reference']-opt['extra']))
        print('cases',idx)

if __name__=='__main__':
    main()
