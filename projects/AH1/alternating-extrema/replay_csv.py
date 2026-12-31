"""Recheck saved scan outcomes directly with AH1 lapse thresholds, no dependencies."""
from collections import Counter
from pathlib import Path
from csv import DictReader
import sys

def main():
    file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('results/witnesses.csv')
    c=Counter()
    with file.open() as f:
        for r in DictReader(f):
            if not r['denominator']:
                assert r['conclusion']=='infeasible'
                c['infeasible']+=1
                continue
            y=list(map(int,r['temperature_numerators_centi_C'].split()))
            d=int(r['denominator'])
            assert len(y)==65 and d>0
            assert all(abs(a-b)<=350*d for a,b in zip(y,y[1:]))
            P=[i for i in range(57) if all(y[i]-y[i+j]<=50*d*j for j in range(1,9))]
            R=[i for i in range(57) if all(y[i]-y[i+j]>75*d*j for j in range(1,5))]
            first=min(P,default=57)
            restart=min((i for i in R if i>first),default=57)
            second=min((i for i in P if i>restart),default=57)
            cuts=[x for x in (first,restart,second) if x<57]
            assert cuts==list(map(int,r['cuts_index0'].split()))
            assert (second<57)==(r['conclusion']=='forced')
            c[len(cuts)]+=1
    assert c=={'infeasible':57,0:9,1:474,2:3,3:165}
    print('Passed. Counts by number of hits on the submitted trajectories',dict(c))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be active')
    main()
