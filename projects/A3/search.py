"""A3 deterministic finite search. Every sign, inclusion and extremum is rational."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def pct(n,x):
    k,r = divmod(100*x,n)
    return None if 2*r==n else k+int(2*r>n)

def variance_num(n,a,b):
    return a*(n-a)+b*(n-b)

def stderr_code(n,v):
    # nearest tenth of a percentage point, ties upward
    q = isqrt(10**6*v//n**3)
    return q+int(4*10**6*v >= (2*q+1)**2*n**3)

def search(n):
    floor,ceil = (n+9)//10,9*n//10
    code = [pct(n,x) for x in range(n+1)]
    by_score = defaultdict(list)
    swappable = []
    for r in range((n+19)//20,n//4+1):
        for x in range(floor,ceil-r+1):
            if code[x] is None or code[x+r] is None:
                continue
            s = variance_num(n,x,x+r)
            by_score[F(r,s)].append((x+r,x,s))
            if x+r==ceil or code[x]!=code[x+1] or code[x+r]!=code[x+r+1]:
                continue
            t = variance_num(n,x+1,x+r+1)
            if s!=t:
                swappable.append((r,x,s,t))
    # Controls contribute zero numerator. Lowest denominator maximizes |T|.
    controls = []
    for group in by_score.values():
        for a,b,u in group:
            for d,c,v in group:
                if a-b!=d-c:
                    controls.append((F(u+v,u*v),a,b,c,d))
    first,best,sensitive = None,None,None
    stable = 0
    if controls:
        minweight = min(controls)
        firstcontrols = min(row[1:] for row in controls)
        for r,x,s,t in swappable:
            if first is None:
                first = (n,r,x,*firstcontrols)
            extra,a,b,c,d = minweight
            effect = F(r*abs(t-s),n)/(t+s+s*t*extra)
            candidate = (-effect,(n,r,x,a,b,c,d))
            best = min(candidate,best) if best else candidate
            if stderr_code(n,s)==stderr_code(n,t):
                sensitive = min(candidate,sensitive) if sensitive else candidate
                stable += 1
    return len(swappable),len(controls),stable,first,best,sensitive

def worlds(spec):
    n,r,x,a,b,c,d = spec
    return [[(y+r,y),(z,z+r),(a,b),(c,d)] for y,z in ((x,x+1),(x+1,x))]

def main():
    with (ROOT/'grid.csv').open('w') as fp, (ROOT/'raw.csv').open('w') as out:
        grid = csv.writer(fp,lineterminator='\n')
        raw = csv.writer(out,lineterminator='\n')
        grid.writerow('n swaps controls stable_swaps_with_controls constructions stable_constructions'.split())
        raw.writerow('n choice world study a b'.split())
        for n in range(101,201):
            sw,ctrl,stable,first,best,sensitive = search(n)
            grid.writerow([n,sw,ctrl,stable,sw*ctrl,stable*ctrl])
            for label,spec in [('first',first),('max',best and best[1]),('stable',sensitive and sensitive[1])]:
                if spec:
                    for w,world in enumerate(worlds(spec)):
                        for i,(a,b) in enumerate(world):
                            raw.writerow([n,label,w,i,a,b])

if __name__=='__main__':
    main()
