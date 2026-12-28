"""Enumerate small cases and score the preregistered scenes."""
import csv
from collections import Counter,defaultdict
from itertools import product
from math import sqrt
from ordinal import arcs,pierce,witness,exhaustive,runs
from simulate import ROOT

def write(name,cols,rows):
    with (ROOT/name).open('w') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)

def small():
    rows=[]
    for h2 in [0,1]:
        counts=Counter()
        first=None
        for y in product(range(4),repeat=6):
            lo=[2*t-h2 for t in y]
            hi=[2*t+h2 for t in y]
            z=pierce(arcs(lo,hi))
            assert len(z)==exhaustive(lo,hi)
            fitted=witness(lo,hi,z)
            r=runs(lo,hi)
            assert 1<=r<=len(z)
            if first is None and r==1 and len(z)>1:
                first=(y,z,fitted)
            counts[len(z),r]+=1
        rows.extend((h2,k,r,n) for (k,r),n in sorted(counts.items()))
        print(h2,counts,first,flush=True)
    write('small.csv','half_width_x2 sources runs count',rows)

def wilson(y,n):
    z=1.959963984540054
    center=(y+z*z/2)/(n+z*z)
    gap=z*sqrt(y*(n-y)/n+z*z/4)/(n+z*z)
    return max(0.,center-gap),min(1.,center+gap)

def test():
    counts=defaultdict(Counter)
    detail=[]
    with (ROOT/'raw.csv').open() as fp:
        for row in csv.DictReader(fp):
            shift=int(row['shift'])
            t=[int(y) for y in row['seconds'].split()]
            for width in ([20,140] if int(row['anisotropic']) else [20]):
                lo=[y-width for y in t]
                hi=[y+width for y in t]
                masks=arcs(lo,hi)
                z=pierce(masks)
                assert masks==arcs([x-shift for x in lo],[x-shift for x in hi])
                fit=witness(lo,hi,z)
                r=runs(lo,hi)
                assert r<=len(z)
                key=tuple(int(row[i]) for i in ('anisotropic','sources','separation','delay'))+(width,)
                n=key[1]
                counts[key].update(dict(total=1,detected=int(len(z)>1),over=int(len(z)>n),
                                        run=int(r>1),gain=int(r==1<len(z))))
                detail.append([row['scene'],key[0],width,len(z),r,' '.join(map(str,z))])
    write('estimates.csv','scene anisotropic width minimum runs sectors',detail)
    summary=[]
    pooling=defaultdict(Counter)
    for key,c in sorted(counts.items()):
        anis,n,angle,delay,width=key
        summary.append([*key,c['total'],c['detected'],c['over'],c['run'],c['gain'],
                        *wilson(c['detected'],c['total'])])
        pooling[anis,n,width]+=c
        if n==2 and angle>=120 and delay<=240:
            pooling[anis,n,width,'target']+=c
    for key,c in pooling.items():
        print(key,c)
    write('summary.csv','anisotropic sources separation delay width n detected over runs gain lo hi',summary)

if __name__=='__main__':
    small()
    test()
