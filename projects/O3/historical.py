"""Coarsening diagnostics for anonymous historical axial patterns, all scores in degrees."""
from collections import defaultdict
from statistics import fmean
import csv
from extract import S,C

MODELS=['nominal','uniform','limit','strict','zero']


def phi(x,a,method):
    # Here u=a/2 and coarse gaps and both breakpoints are multiples of 10.
    if method=='zero':
        return 0
    if x==2*a:
        return {'nominal':a,'limit':a/2,'uniform':a/2-10/6,'strict':0}[method]
    if x==a and method=='uniform':
        return 10/6
    return x-a if a<x<2*a else 0


def delta(g,h,a,method):
    return phi(g+h,a,method)-phi(g,a,method)-phi(h,a,method)


def actual(points,i,a):
    angle=points[i]
    left=min((angle-x)%C for j,x in enumerate(points) if i!=j)
    right=min((x-angle)%C for j,x in enumerate(points) if i!=j)
    if min(left,right)==0:
        return 0.,False
    return delta(left,right,a*S,'nominal')/S,2*a*S in (left,right,left+right)


def pattern(gaps):
    return ' '.join(map(str,min(seq[i:]+seq[:i] for seq in [gaps,gaps[::-1]] for i in range(len(seq)))))


def rows():
    with open('geometry.csv') as f:
        for r in csv.DictReader(f):
            origin=int(r['origin'])
            site=int(r['site'])
            gaps,off,err=([int(v) for v in r[c].split()] for c in ['gaps_deg','offset_ndeg','reciprocal_error_ndeg'])
            coarse=[sum(gaps[:j])*S for j in range(len(gaps))]
            fine=[c+z for c,z in zip(coarse,off)]
            high=[c+z for c,z in zip(fine,err)]
            for a in ([30] if origin else [30,20,40]):
                for i,h in enumerate(gaps):
                    g=gaps[i-1]
                    target,contact=actual(fine,i,a)
                    other,_=actual(high,i,a)
                    yield dict(origin=origin,site=site,pattern=pattern(gaps),a=a,i=i,g=g,h=h,
                               tied=int(2*a in (g,h,g+h)),fine_contact=int(contact),fine=target,high=other,
                               **{m:delta(g,h,a,m) for m in MODELS})


def summary(data,label,group=None,target='fine'):
    groups=defaultdict(list)
    for j,r in enumerate(data):
        groups[j if group is None else r[group]].append(r)
    def mean(fn):
        return fmean(fmean(fn(r) for r in v) for v in groups.values())
    def sign(x):
        return 0 if abs(x)<1e-10 else (1 if x>0 else -1)
    for m in MODELS:
        yield [label,len(data),len(set(r['site'] for r in data)),len(set(r['pattern'] for r in data)),
               m,mean(lambda r:r['fine_contact']),mean(lambda r:r[m]-r[target]),
               mean(lambda r:(r[m]-r[target])**2),mean(lambda r:abs(r[m]-r[target])),
               mean(lambda r:sign(r[m])!=sign(r[target])),
               mean(lambda r:sign(r[m])*sign(r[target])==-1)]


def main():
    allrows=list(rows())
    with open('deletions.csv','w',newline='') as dst:
        out=csv.DictWriter(dst,fieldnames=list(allrows[0]))
        out.writeheader()
        out.writerows(allrows)
    with open('metrics.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow('subset n sites patterns model fine_contact bias mse mae sign_diff opposite'.split())
        for origin,a in [(0,30),(5,30),(0,20),(0,40)]:
            subset=[r for r in allrows if (origin,a)==(r['origin'],r['a'])]
            tied=[r for r in subset if r['tied']]
            if (origin,a)==(0,30):
                print('primary',len(tied),len(subset),'fine contacts',sum(r['fine_contact'] for r in tied))
                specs=[(tied,'primary'),(subset,'all'),([r for r in tied if not r['fine_contact']],'no_contact'),
                       (tied,'site','site'),(tied,'pattern','pattern'),(tied,'high',None,'high')]
            else:
                specs=[(tied,'shifted' if origin else 'a'+str(a))]
            for spec in specs:
                if not spec[0]:
                    print(spec[1],'no data')
                    continue
                results=list(summary(*spec))
                out.writerows(results)
                print(spec[1],len(spec[0]),'MSEs',*[round(r[7],4) for r in results],
                      'improvement',round(1-results[1][7]/results[0][7],4) if results[0][7] else 'undefined')


if __name__=='__main__':
    main()
