"""Generate synthetic shifted ages and all perturbation directions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv

ROOT=Path(__file__).resolve().parent
G=(F(1,4),F(1),F(4))
H=(F(0),F(1,4),F(1),F(4),F(16))
Q=(F(1,20),F(1,8),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(9,10),F(1))

def dates(g,h):
    x=(-2,-1,0,1,1+g,2+g,3+g,4+g)
    t=tuple(v if v<=1 else v+h for v in x)
    return x,t

def records():
    for g,h in product(G,H):
        x,t=dates(g,h)
        yield 'exact',g,h,'0',' '.join(map(str,x)),' '.join(map(str,t))
    for h in (0,4):
        x,t=dates(1,h)
        for signs in product((-1,1),repeat=8):
            adjusted=[a+F(s,100) for a,s in zip(t,signs)]
            yield ('noise',1,h,''.join('+' if s>0 else '-' for s in signs),
                   ' '.join(map(str,x)),' '.join(map(str,adjusted)))

def save(name,cols,rows):
    with (ROOT/name).open('w') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)

if __name__=='__main__':
    save('raw.csv','case g H pattern depths ages',records())
