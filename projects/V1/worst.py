"""Verify a specific extreme using scalar sums, without importing the scoring code."""
import csv

def directions(w):
    return [(b>a)-(b<a) for a,b in zip(w,w[1:])]

with open('widths1.csv') as f:
    rows=[r for r in list(csv.reader(f))[1:] if r[0]=='1880']
target,=[r for r in rows if r[1:3]==['az619','DG-012']]
refs=[directions(list(map(int,r[3:]))) for r in rows if r[1]!='az619']
x=list(map(int,target[3:]))[15:46]
del x[4]
s=directions(x)
def score(ref,k):
    return sum(a*b for a,b in zip(s,ref[15+k:]))
for drop in (42,56,57):
    rivals=[]
    for k in range(-14,15):
        if k==3:continue
        # A subset of the remaining size has minimum advantage
        # when it consists of precisely the smallest individual margins.
        a=sorted(score(r,3)-score(r,k) for r in refs)
        rivals.append((sum(a[:len(a)-drop]),k))
    print(len(refs),drop,min(rivals))
    assert (min(rivals)[0]>0)==(drop<57)
