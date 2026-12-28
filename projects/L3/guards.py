"""Exploratory, fixed-window guard test. See guards.md."""
from analyze import SCALE,write
from fractional import solve,display
from synthetic_check import intervals,generated
from datetime import date,timedelta
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import csv


def independent(days,relevant):
    walls={F(s+offset,d) for d in (1,2) for s in range(1-days,days)
           for offset in (-4,-1,0,1,4)}
    walls=sorted({x for x in walls if abs(x)<=8}|{F(-8),F(8)})
    ts=sorted(set(walls)|{(x+y)/2 for x,y in zip(walls,walls[1:])})
    hits=defaultdict(set)
    for i,h in enumerate(ts):
        for mask in generated(days,h):
            if mask in relevant:hits[mask].add(i)
    return {mask:intervals(ts,hits[mask]) for mask in relevant}


def main():
    daily={date.fromisoformat(r['date']):tuple(map(int,r['cell_gaps'].split()))
           for r in csv.DictReader(open('daily.csv')) if r['site']=='Aus' and r['panel']=='east'}
    rows=[]
    for g in [0,1,4]:
        pending=[]
        for start,cut in product((date(2015,7,28),date(2016,2,28)),[-10,-5,-1,0,1,5,10]):
            masks=tuple(sum(1<<i for i,v in enumerate(daily[start+timedelta(t)]) if v>cut*SCALE)
                        for t in range(-g,5+g))
            pending.append((start,cut,masks))
        alt=independent(5+2*g,{m for _,_,m in pending})
        for start,cut,m in pending:
            fit,w=solve(m,3)
            assert alt[m]==display(fit)
            rows.append([start,g,cut,' '.join(map(str,m)),int(all(m[g:g+5])),
                         int(bool(fit)),display(fit),' '.join('|'.join(map(str,j)) for j in w)])
            if cut==0:print(*rows[-1])
    write('guards.csv','start guard shift_centi masks daily_coverage fit intervals witnesses',rows)

if __name__=='__main__':
    main()
