"""Exact checks, independent-phase means and conditional worst-case ranges in minutes."""
import csv
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement
from math import lcm, prod

def pack(n):
    return ' '.join(map(str,n))

def write(name,header,rows):
    with open(name+'.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header.split(),*rows])

def independent(n):
    return 60*sum(Q((-1)**i*prod(s),(i+1)*max(n)**(i+1))
                  for i in range(len(n)+1) for s in combinations(n,i))

def tail(L,h,p):
    # On (t,t+1), mean wait to next bus is .5 plus empty complete ticks.
    return sum(1+2*min((a-1-t)%b for a,b in zip(p,h)) for t in range(L))

def energy(L,h,p):
    times=sorted(t for x,d in zip(p,h) for t in range(x,L,d))
    return sum((x-y)**2 for x,y in zip(times[1:]+[times[0]+L],times))

def read():
    outputs=[]
    grid=[]
    cases={}
    for r in csv.DictReader(open('phases.csv')):
        n,h,p=[tuple(map(int,r[key].split())) for key in ['counts','periods','phase']]
        L,s,t,a,b=[int(r[key]) for key in ['ticks','states','ntied','aligned','worst']]
        k=len(n)
        assert L==lcm(*n) and h==tuple(L//x for x in n)
        assert len(p)==k and all(0<=x<d for x,d in zip(p,h))
        assert s*lcm(*h)==prod(h) and 1<=t<=s
        assert tail(L,h,p)==energy(L,h,p)==b>=a==energy(L,h,[0]*k)
        if k==2:
            u,v=h
            assert b==a==L*v-(L//(u*v))*(v**3-v)//3
        if len(set(n))==1:
            assert b==L and energy(k*L,[k]*k,range(k))==k*L
        if max(n)<=7 and k<=3:
            for scale in [1,2]:
                H=[x*scale for x in h]
                vals=[energy(scale*L,H,x) for x in product(*(range(d) for d in H))]
                assert max(vals)==b*scale**2
                if scale==1:assert vals.count(b)==t*lcm(*h)
                grid.append([pack(n),scale,len(vals),max(vals),vals.count(b*scale**2)])
        mean=independent(n)
        even=Q(30,sum(n))
        aligned=Q(30*a,L**2)
        worst=Q(30*b,L**2)
        assert even<=mean<=worst<=Q(30,max(n)) and even<=aligned
        outputs.append([pack(n),even,mean,aligned,worst,worst-even,worst-aligned])
        assert n not in cases
        cases[n]=(worst,worst-aligned,s,t)
    assert set(cases)=={n for k in [2,3,4] for n in combinations_with_replacement(range(2,11 if k==4 else 21),k)}
    write('waits','counts even independent aligned worst excess gain',outputs)
    write('grid','counts scale labeled max_energy maximizing',grid)
    print('direct checks',len(grid),'labeled schedules',sum(x[2] for x in grid))
    return cases

def headways(n,tie):
    return tuple((120+x-(tie=='down'))//(2*x) for x in n)

def reports(cases):
    rows=[]
    for k in [2,3,4]:
        d={n:v for n,v in cases.items() if len(n)==k}
        gap=max(v[1] for v in d.values())
        print('lines cases states nonaligned_better ties max_gain examples',k,len(d),
              sum(v[2] for v in d.values()),sum(v[1]>0 for v in d.values()),
              sum(v[3]>1 for v in d.values()),gap,[n for n,v in d.items() if v[1]==gap][:5])
        for hi in ([20,12] if k<4 else [10]):
            for tie in ['up','down']:
                groups=defaultdict(list)
                for n,(w,_,_,_) in d.items():
                    if max(n)<=hi:groups[headways(n,tie),sum(n)].append((w,n))
                widths=[]
                multi=0
                for (r,N),members in sorted(groups.items()):
                    low=min(members)[0]
                    high=max(members)[0]
                    multi+=len(members)>1
                    a,b=[' | '.join(pack(n) for w,n in members if w==bound) for bound in (low,high)]
                    rows.append([k,hi,tie,pack(r),N,len(members),low,high,high-low,a,b])
                    widths.append((high-low,r,N,a,b))
                z=max(x[0] for x in widths)
                print('cap tie groups multi nonzero six_seconds max_width',hi,tie,len(groups),multi,
                      sum(x[0]>0 for x in widths),sum(x[0]>=Q(1,10) for x in widths),z,
                      [x[1:] for x in widths if x[0]==z][:3] if z else '')
    write('reports','lines cap tie rounded trips alternatives low high width argmin argmax',rows)

if __name__=='__main__':
    reports(read())
