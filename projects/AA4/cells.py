"""Construct exactly the labeled balanced binary cells in lexicographic order."""
from itertools import product
import gzip


def cells():
    words=[''.join(v) for v in product('01',repeat=6) if v.count('1')==3]
    rows=[(s,int(s,8)) for s in words]
    # Six independent base-8 digits. A carry is impossible.
    pairs={}
    for a,b in product(rows,repeat=2):
        pairs.setdefault(a[1]+b[1],[]).append(a[0]+b[0])
    for a,b,c,d in product(rows,repeat=4):
        remainder=int('333333',8)-a[1]-b[1]-c[1]-d[1]
        for tail in pairs.get(remainder,[]):
            yield a[0]+b[0]+c[0]+d[0]+tail


if __name__=='__main__':
    with open('cells.txt.gz','wb') as f:
        f.write(gzip.compress(''.join(s+'\n' for s in cells()).encode(),compresslevel=1,mtime=0))
