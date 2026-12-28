"""Independent J3 assessment from band totals, using integer-rational comparisons."""
import csv,gzip
from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter,defaultdict
from pathlib import Path
root=Path(__file__).parent
carriers='AA AS B6 DL F9 NK UA WN'.split()


def panels():
    base=defaultdict(dict)
    bands=defaultdict(dict)
    audit=defaultdict(Counter)
    with gzip.open(root/'cells.csv.gz','rt') as f:
        for m,x,y,c,z,*nums in list(csv.reader(f))[1:]:
            a=tuple(map(int,nums))
            n,t,cap,raw,late=a
            assert c in carriers and z in ['-1','0','1','2','3']
            assert 0<=late<=n and 0<=t and 15*late<=cap<=min(raw,180*n)
            assert c not in bands[x+y,m,z]
            bands[x+y,m,z][c]=a
            d=base[x+y,m]
            d[c]=tuple(map(sum,zip(a,d.get(c,[0]*5))))
            audit[m].update(completed=n,cancelled=t,unassigned_band=(n+t)*(z=='-1'))
    for r in csv.DictReader(open(root/'audit.csv')):
        a=audit.pop(r['month'])
        assert all(a[k]==int(r[k]) for k in ['completed','cancelled','unassigned_band'])
        assert int(r['all_rows'])==sum(int(r[k]) for k in ['other_carriers','invalid_flags','diversions','invalid_delay','completed','cancelled'])
    assert not audit
    return base,{k:v for k,v in bands.items() if k[-1]!='-1'}


def rates(a):
    n,k,s,u,l=a
    b=n+k
    return (Q(s,n),Q(s+360*k,b),Q(s+180*k,b),Q(s+720*k,b),
            Q(u,n),Q(u+360*k,b),Q(l,n),Q(l+k,b),Q(k,b),Q(s,b))


def outcome(rows):
    seq=list(rows)
    v=[sum(c) for c in zip(*seq)]
    a,b=v[:2]
    flip=a*b<0
    # Optimize the same-sign margin for each metric independently;
    # any loss of strict sign anywhere fails the robust test.
    robust=penalty=False
    if flip:
        sign=1 if a>0 else -1
        margins=[(sign*r[0],-sign*r[2],-sign*r[3]) for r in seq]
        penalty=sum(min(x[1:]) for x in margins)>0
        weak1=sum(min(z[0]*q for q in [3,5]) for z in margins)
        weak2=sum(min(p*q for p in z[1:] for q in [3,5]) for z in margins)
        robust=min(weak1,weak2)>0
    return v,dict(reversal=flip,tie=not a or not b,penalty=penalty,robust=robust,
                  uncapped=v[4]*v[5]<0,failure=v[6]*v[7]<0,
                  crosses=bool(v[8] and v[2]*v[3]<=0),flat=v[8]==0)


def stable(a,b,grouped):
    return all((a-sum(x[0] for x in g))*(b-sum(x[1] for x in g))<0 for g in grouped.values())


def assess(panel,band):
    matches=defaultdict(list)
    for (route,month,*_),data in panel.items():
        valid={c:rates(v) for c,v in data.items() if v[0]>=(3 if band else 10) and sum(v[:2])>=(5 if band else 20)}
        for p in combinations(sorted(valid,key=carriers.index),2):
            x,y=map(valid.get,p)
            matches[p].append((route,month,tuple(a-b for a,b in zip(x,y))))
    summary=Counter()
    routes=Counter()
    examples=[]
    selected=set()
    for p in combinations(carriers,2):
        R=defaultdict(list)
        M=defaultdict(list)
        for r,m,vector in matches[p]:
            R[r].append(vector)
            M[m].append(vector)
        if not band:
            for r,g in R.items():
                if len(g)<9:continue
                v,result=outcome(g)
                routes.update(total=1,**result)
                if result['robust'] or (result['reversal'] and not examples):
                    examples.append((p,r,len(g),float(v[0]/len(g)),float(v[1]/len(g)),result['robust']))
        n=len(matches[p])
        if n<100 or len(R)<10 or len(M)<12:
            print('excluded',p,n,len(R),len(M))
            continue
        v,result=outcome(z for r,m,z in matches[p])
        a,b=v[:2]
        survives=result['reversal'] and stable(a,b,M) and stable(a,b,R)
        summary.update(total=1,stable=survives,**result)
        if result['reversal']:selected.add(p)
        print('band' if band else 'primary',p,n,len(R),round(float(a/n),5),round(float(b/n),5),
              round(float(-v[9]/v[8]),4) if v[8] else 'flat',survives,[k for k,x in result.items() if x])
    print('summary',band,summary)
    if not band: print('individual routes',routes,'examples',examples)
    return selected


if __name__=='__main__':
    base,bands=panels()
    first=assess(base,False)
    second=assess(bands,True)
    print('Shared reversals',sorted(first&second))
