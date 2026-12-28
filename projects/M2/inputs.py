"""Deterministic synthetic baselines for M2. No external data."""
from itertools import product,accumulate
from pathlib import Path
import csv

ROOT=Path(__file__).resolve().parent

def baselines(T):
    for body in product(range(-2,3),repeat=T-1):
        p=(0,*body,0)
        if all(abs(x-y)<=2 for x,y in zip(p,p[1:])):
            yield p

def profiles(H,D,K):
    m=H-1
    guard=[0]*(K+2*H+D)
    def pulse(deltas,length):
        ascent=list(accumulate(deltas))
        return ascent+[ascent[-1]]*(length-1)+ascent[-2::-1]
    high=pulse([1]*(4*m+1),1)
    rapid=pulse([2]*m+[0]*(2*m)+[2]*m,D)
    smooth=pulse([1]*(4*m),D)
    assert sum(rapid)==sum(smooth)
    for first,last in ((rapid,smooth),(smooth,rapid)):
        yield tuple(guard+high+guard+first+guard+[-1]*(sum(high)+sum(first))
                    +guard+last+guard+[-1]*sum(last)+guard)

def write(name,cols,rows):
    with (ROOT/name).open('w') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)

if __name__=='__main__':
    write('profiles.csv','H D K pair_member P powers',
          ((H,D,K,i,4*(H-1)+2,' '.join(map(str,p)))
           for H,D,K in product(range(2,7),range(1,6),(1,2,4,8,16))
           for i,p in enumerate(profiles(H,D,K))))
    write('tiny.csv','T powers',((T,' '.join(map(str,p))) for T in (5,6,7) for p in baselines(T)))
