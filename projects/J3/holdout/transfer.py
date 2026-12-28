"""Direct fractional check of the seven registered temporal comparisons."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from pathlib import Path
import gzip,csv

targets=[('AS-UA','SEA-IAD'),('AS-WN','SAN-HNL'),('AS-WN','SJC-SEA'),
         ('DL-UA','SEA-IAD'),('UA-WN','TUS-DEN'),('B6-NK',''),('UA-WN','')]

def load(root):
    cells=defaultdict(lambda:[0,0,0])
    with gzip.open(root/'cells.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            key=r['carrier'],r['origin']+'-'+r['dest'],r['month']
            for i,col in enumerate(('completed','cancelled','capped_minutes')):
                cells[key][i]+=int(r[col])
    return {k:v for k,v in cells.items() if v[0]>=10 and sum(v[:2])>=20}

def loss(cell,p):
    o,c,s=cell
    return Q(s,o) if p is None else Q(s+c*p,o+c)

def direction(z):
    return (z>0)-(z<0)

def check(root):
    cells=load(root)
    reported={}
    for name in ('primary','routes'):
        with open(root/(name+'.csv')) as f:
            for r in csv.DictReader(f):
                reported[r['pair'],r['route']]=r
    out={}
    for pair,route in targets:
        x,y=pair.split('-')
        data={}
        for (carrier,j,m),v in cells.items():
            if carrier!=x or (route and j!=route) or (y,j,m) not in cells:continue
            data[j,m]=[loss(v,p)-loss(cells[y,j,m],p) for p in (None,360,180,720)]
        routes={j for j,m in data}
        months={m for j,m in data}
        n=len(data)
        ok=(n>=9 if route else n>=100 and len(routes)>=10 and len(months)==12)
        if not ok:continue
        b,d=(sum(vals[i] for vals in data.values()) for i in (0,1))
        orient=direction(b)
        flip=b*d<0
        if route:
            # Minimize separately because both strict inequalities must hold everywhere.
            baseline=sum(min(orient*w*v[0] for w in (3,5)) for v in data.values())
            adverse=sum(min(-orient*w*v[t] for w,t in product((3,5),(2,3))) for v in data.values())
            passed=baseline>0 and adverse>0
        else:
            passed=flip
            for i,labels in enumerate((routes,months)):
                dropped=defaultdict(lambda:[Q(0),Q(0)])
                for key,v in data.items():
                    dropped[key[i]][0]+=v[0]
                    dropped[key[i]][1]+=v[1]
                passed &= all(orient*(b-u)>0 and orient*(d-v)<0 for u,v in dropped.values())
        ref=reported[pair,route]
        assert int(ref['n'])==n and bool(int(ref['reversal']))==flip
        assert int(ref['robust' if route else 'stable'])==passed
        assert max(abs(float(v/n)-float(ref[k])) for v,k in ((b,'baseline'),(d,'loss360')))<1e-7
        out[pair,route]=(n,orient,flip,passed,float(b/n),float(d/n))
    return out

original=check(Path('..'))
assert len(original)==7 and all(v[3] for v in original.values())
fresh=check(Path('.'))
with open('transfer.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('pair route prior_direction eligible n direction flip passes baseline loss360 retained'.split())
    for key in targets:
        old=original[key][1]
        if key not in fresh:
            w.writerow([*key,old,False,*['']*7])
            continue
        v=fresh[key]
        w.writerow([*key,old,True,*v,v[3] and v[1]==old])
