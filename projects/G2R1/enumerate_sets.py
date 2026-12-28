"""Direct exact projection for retained visits. q denotes h in quarters."""
import csv
from fractions import Fraction as F
from itertools import combinations


def residual(Y,q,first,second):
    t=[4*i for i in first]+[4*i+q for i in second]
    n=len(t)
    St=sum(t)
    Z=len(second)
    tt=n*sum(x*x for x in t)-St*St
    tz=n*sum(t[len(first):])-St*Z
    zz=n*Z-Z*Z
    return F(tt*zz-tz*tz,n*tt)


def rows():
    for Y in range(2,10):
        for q in range(1,4):
            for k in range(Y+1):
                for u in range(Y-k,Y+1):
                    v=2*Y-k-u
                    low=None
                    count=0
                    for first in combinations(range(Y),u):
                        for second in combinations(range(Y),v):
                            count+=1
                            info=residual(Y,q,first,second)
                            if low is None or info<low:
                                low,win=info,(first,second)
                    witness=[' '.join(map(str,part)) for part in win]
                    yield Y,q,k,u,v,count,low,*witness


if __name__=='__main__':
    with open('raw.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('Y quarters k u v subsets minimum early_years late_years'.split())
        w.writerows(rows())
