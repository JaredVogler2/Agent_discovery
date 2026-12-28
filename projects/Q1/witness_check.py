"""Independent substitution of spread witnesses in original inequalities."""
import csv
from fractions import Fraction as F
from itertools import groupby
from connect import A,B,d,e

def interp(table,scale,time):
    i=int(time)
    assert 500<=time<12500
    return [((i+1-time)*x+(time-i)*y)/scale for x,y in zip(table[i],table[i+1])]

seen=set()
with open('spread.csv') as f:
    for key,rows in groupby(csv.DictReader(f),lambda r:(int(r['lab']),int(r['delay']))):
        lab,delay=key
        assert key not in seen
        seen.add(key)
        errors=[]
        prev_t=prev_u=0
        pairs=[]
        shifts=set()
        claimed=set()
        for row in rows:
            x,m,t,u,eps,offset,cap=[F(row[k]) for k in ('x','m','terrestrial','marine','epsilon','delta','cap')]
            a,s=interp(A,d,t)
            b,r=interp(B,e,u)
            assert abs(x-a)<=lab+s and abs(m-b-offset-eps)<=lab
            assert abs(eps)<=r==cap and abs(t-u)<=delay
            assert prev_t<t and prev_u<u
            prev_t,prev_u=t,u
            errors.append(eps)
            shifts.add(offset)
            claimed.add(F(row['spread']))
            pairs.append((x,m))
        assert pairs==[(1040,1591),(1145,1723),(1260,1768)] and len(shifts)==1
        assert claimed=={max(errors)-min(errors)}
        print(lab,delay,max(errors)-min(errors))
assert seen=={(20,0),(20,5),(25,0),(25,5)}
