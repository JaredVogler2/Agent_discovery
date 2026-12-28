"""Exact partition in g=G/A for the 2025 tight-coupling cohort."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import csv
from analyze import dispatch

LEFT = F(3,5)
RIGHT = F(1)
SUN = [F(v,100) for v in (10,25,45,65,80,95,95,80,65,45,25,10)]


def roots(knots,functions):
    # Inputs are affine on each interval between existing knots.
    for a,b in pairwise(sorted(knots)):
        for f,h in combinations(functions,2):
            p,q = f(a)-h(a), f(b)-h(b)
            if p*q<0:
                knots.add(a+(b-a)*p/(p-q))


def compute(values):
    A,D,B,C,R,E = values
    rho = max(B,C,R)/A
    P = [D*f for f in SUN]
    knots = {LEFT,RIGHT}
    for p in P:
        v=min(A,p)
        for w in (rho,1):
            for g in (v/A,(w*p+(1-w)*v-min(C,w*p))/A):
                if LEFT<g<RIGHT:
                    knots.add(g)

    def total(g,w):
        return sum(min(C,w*p,w*p+(1-w)*min(A,p)-min(A*g,p)) for p in P)
    def bound(g,w):
        return min(E,12*R,12*A*g,total(g,w))
    for w in (rho,1):
        roots(knots,[lambda g:total(g,w),lambda g:min(E,12*R),lambda g:12*A*g])
    roots(knots,[lambda g:5*bound(g,rho),lambda g:4*bound(g,1)])

    def material(g):
        high = bound(g,1)
        return high>0 and 5*bound(g,rho)<=4*high

    atoms = [(g,g) for g in knots if material(g)]
    for a,b in pairwise(sorted(knots)):
        m = (a+b)/2
        for w in (rho,1):
            assert 2*bound(m,w)==bound(a,w)+bound(b,w)
        if material(m):
            atoms.append((a,b))
    merged = []
    for a,b in sorted(atoms):
        if merged and merged[-1][1]==a and material(a):
            merged[-1]=(merged[-1][0],b)
        else:
            merged.append((a,b))
    def inside(g):
        return any(a<g<b or (g in (a,b) and material(g)) for a,b in merged)
    for a,b in pairwise(sorted(knots)):
        for g in (a,(a+b)/2,b):
            assert inside(g)==material(g)
    err=0.
    for g in (F(9,10),F(19,20)):
        for w in (rho,F(1)):
            check=dispatch(tuple(map(float,values)),float(A*g),
                           [(float(w),float(rho/w)),(float(1-w),0.)])
            err=max(err,abs(check-float(bound(g,w))))
            assert err<=1e-7*max(1,float(A))
    desc=' '.join(('[' if material(a) else '(')+str(a)+','+str(b)+(']' if material(b) else ')')
                  for a,b in merged)
    band = any((a<F(19,20) or (a==F(19,20) and material(a))) and b==1 and material(1) for a,b in merged)
    return [desc,len(merged),int(material(1)),int(material(F(19,20))),int(material(F(9,10))),
            int(band),len(knots),err]


def main():
    result=[]
    with open('ratings.csv') as f, open('caps.csv','w') as dest:
        out=csv.writer(dest)
        out.writerow('plant intervals components at100 at95 at90 throughout95 knots error'.split())
        for r in csv.DictReader(f):
            if r['year']=='2025' and r['coupling']=='DC Tightly Coupled':
                row=compute([F(r[k]) for k in 'ADBCRE'])
                out.writerow([r['plant'],*row])
                result.append(row)
    print('rows', len(result))
    print('at100 at95 at90 throughout95',*(sum(r[j] for r in result) for j in range(2,6)))
    print('nonempty',sum(r[1]>0 for r in result))
    print('fail_single_top',sum(r[1]>0 and (r[1]!=1 or not r[2]) for r in result))
    print('max LP discrepancy',max(r[-1] for r in result))


if __name__=='__main__':
    main()
