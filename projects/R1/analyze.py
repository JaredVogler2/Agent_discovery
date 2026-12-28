"""Exact finite identification by dynamic programming over contiguous runs."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import Counter
from statistics import median
import csv
from screen import groups,screen,interval


def solve(distributions,n=61):
    # score all monochrome runs with contained mass of their color
    gain=[]
    for dist in distributions:
        g=[[0]*(n+1) for _ in range(n+2)]
        for (a,b),w in dist.items():
            assert 1<=a<=b<=n
            g[a][b]+=w
        for a in range(n,0,-1):
            for b in range(a,n+1):
                g[a][b]+=g[a+1][b]+g[a][b-1]-g[a+1][b-1]
        assert g[1][n]==1
        gain.append(g)
    best=[[(0,())] for _ in gain]
    for j in range(1,n+1):
        for color,g in enumerate(gain):
            best[color].append(max((best[1-color][a-1][0]+g[a][j],
                                   best[1-color][a-1][1]+((a,j,color),))
                                   for a in range(1,j+1)))
    value,path=max(b[n] for b in best)
    prefix=max(gain[c][1][j]+gain[1-c][j+1][n] for c in (0,1) for j in range(n+1))
    return value-1,prefix-1,path


def test():
    n=3
    possibilities=list(combinations_with_replacement(combinations_with_replacement(range(1,n+1),2),2))
    def assignments(pair):
        return list(map(Counter,product(*(range(a,b+1) for a,b in pair))))
    for x,y in product(possibilities,repeat=2):
        # Integral matching after scaling both samples by two.
        actual=min(F(sum((i-j).values()),2) for i in assignments(x) for j in assignments(y))
        assert actual==solve([{k:F(v,2) for k,v in Counter(p).items()} for p in (x,y)],n)[0]
    print(len(possibilities)**2,'brute-force comparisons passed')


def stratum(r):
    return (sum(r['age']>=a for a in [30,50,70]),r['owner']=='01',r['material'] in ('1','2','5','6'))


def compare(state,panels,mode,out):
    data=[screen(panel,mode)[0] for panel in panels]
    counts=[Counter(map(stratum,recs)) for recs in data]
    overlap=counts[0]&counts[1]
    tot=sum(overlap.values())
    distributions=[]
    for recs,c in zip(data,counts):
        d=Counter()
        for rec in recs:
            z=stratum(rec)
            weight=F(overlap[z],c[z]*tot) if mode=='standard' else F(1,len(recs))
            d[interval(rec,mode)]+=weight
        distributions.append(d)
    D,B,runs=solve(distributions)
    witness=' '.join(f'{a}-{b}' for a,b,i in runs if i==0)
    risks=[sum(w for k,w in d.items() if k[j]<=60) for d in distributions for j in (1,0)]
    out.writerow([state,mode,tot,*map(len,data),*map(float,risks),str(D),float(D),float(B),float(D/2),witness])
    return D


def describe(state,era,panel,out):
    rows=screen(panel)[0]
    n=len(rows)
    def med(key):
        return median(r[key] for r in rows)
    def rate(pred):
        return sum(map(pred,rows))/n
    detection=[]
    for r in rows:
        t=next((i for i,y in enumerate(r['ratings']) if y<=4),None)
        detection.append((r['months'][t],12*t) if t else (61,61))
    cdfs=[[sum(x[j]<=t for x in detection)/n for t in range(61)] for j in [0,1]]
    out.writerow([state,era,n,med('age'),rate(lambda r:r['owner']=='01'),rate(lambda r:r['nominal']=='12'),
                  rate(lambda r:r['nominal']=='24'),med('lag'),sum(r['repeats'] for r in rows)/(6*n),
                  med('gap'),cdfs[0][-1],cdfs[1][-1]])
    return cdfs


def main():
    test()
    data=dict(groups())
    with open('results.csv','w',newline='') as f,open('profile.csv','w',newline='') as g,open('contrasts.csv','w',newline='') as h:
        out,prof,contr=map(csv.writer,(f,g,h))
        out.writerow('state mode overlap early late L1 U1 L2 U2 exact D prefix move_each early_set'.split())
        prof.writerow('state era n age state_owned nominal12 nominal24 lag repeated gap detected60 releases5'.split())
        contr.writerow('state month actual_late_minus_early report_late_minus_early'.split())
        for state in ('OH','PA'):
            panels=[data[state,era] for era in (2012,2019)]
            early,late=[describe(state,era,data[state,era],prof) for era in (2012,2019)]
            for t in range(61):
                contr.writerow([state,t,*[late[j][t]-early[j][t] for j in [0,1]]])
            base=compare(state,panels,'primary',out)
            for mode in ['alternate','visits','month','six','loose','short','standard']:
                val=compare(state,panels,mode,out)
                if mode in ('alternate','visits','month','six'):
                    assert val<=base


if __name__=='__main__':
    main()
