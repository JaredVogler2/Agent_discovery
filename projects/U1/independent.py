"""Independent compatibility in FFT bins using rational carrier intervals."""
from fractions import Fraction as F
from collections import defaultdict
import csv,sys
part=sys.argv[1]
peaks=defaultdict(list)
with open('peaks'+part+'.csv') as f:
    for r in csv.DictReader(f):
        amp=float(r['amplitude'])
        if amp>0 and amp>=6*float(r['background']):
            peaks[r['id']].append((amp,int(r['bin'])))
def intersect(a,b):
    lo=max(a[0],b[0])
    hi=min(a[1],b[1])
    return (lo,hi) if lo<=hi else None
def assess(record):
    shaft=F(record['rpm'])/15
    carrier=[(shaft*F(s)*F(197,200),shaft*F(s)*F(203,200)) for s in ('5.4152','3.5848')]
    lines=sorted(peaks[record['id']],key=lambda p:(-p[0],p[1]))
    def possible(b,j,k,m=0):
        return intersect(b,((j-1-shaft*m)/k,(j+1-shaft*m)/k))
    for _,j in lines:
        fits=[possible(c,j,k) for c,k in zip(carrier,(2,3))]
        if any(fits):break
    else:return '- none'
    if not all(fits):return str(j)+' unshared'
    calls=[]
    for ks in [(3,2),(4,6),(1,1)]:
        found=[]
        for i,k in enumerate(ks):
            for _,p in lines:
                if possible(fits[i],p,k) and not any(
                    possible(fits[1-i],p,l,m) for l in range(1,8) for m in (-1,0,1)):
                    found.append('IO'[i])
                    break
        calls.append(''.join(found) or '-')
    return str(j)+' '+' '.join(calls)
with open('runs'+part+'.csv') as f:
    for r in csv.DictReader(f):
        print(r['id'],r['label'],assess(r) if r['status']=='ok' else r['status'])

