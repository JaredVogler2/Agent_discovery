"""Additional registered three-bit tags and four-sector histograms."""
import csv,gzip,cmath,math
from collections import defaultdict
from itertools import combinations
from support import Projection,scores

EPS=1e-7
negligible=[]
def tag_signed(z):
    assert -1-EPS<=z<=1+EPS
    # Preserve exact bin boundaries within floating-point roundoff.
    v=4*(z+1)
    if abs(v-round(v))<1e-12:
        v=round(v)
    j=min(7,max(0,math.floor(v)))
    lo=j/4-1
    hi=lo+.25
    candidates=[lo,hi]+[t for t in (-math.sqrt(.5),math.sqrt(.5)) if lo<=t<=hi]
    return max((math.sqrt(max(0,1-u*u))+abs(u))*math.sqrt(.5) for u in candidates)

def score(records,row):
    low=[(a,w) for a,w in records if w<=30]
    r=sum(cmath.rect(w,math.radians(a)) for a,w in records if w>30)
    h=sum(cmath.rect(w,math.radians(a)) for a,w in low)
    beta=math.degrees(cmath.phase(r))
    n=len(low)
    d=30*n
    offset=abs(r)/math.sqrt(2)
    observed=abs((h/r).imag)*offset-(h/r).real*offset-offset
    assert (observed>0)==bool(int(row['turn']))
    sine=tag_signed((h/r).imag*abs(r)/d)
    counts=[0]*8
    for a,_ in low:
        counts[int((a+22.5)//45)%8]+=1
    m=counts.index(max(counts))
    worst=max(Projection([0]*8,m,[30]*n,scores(theta,8,True)).maximum()
              for theta in (beta-135,beta+135))
    margins={'full':float(row['cap_mode_value']),'low':worst-offset,'signed':d*sine-offset}
    for rot in (0,22.5,45,67.5):
        bins=[int((a-rot+45)//90)%4 for a,w in low]
        margins['four_'+str(rot)]=max(sum(30*values[b] for b in bins) for values in
            [scores(theta-rot,4,True) for theta in (beta-135,beta+135)])-offset
    margins['eight']=float(row['cap_oracle_value'])
    if row['day'].startswith('2024-'):
        from controls import extra
        small,added=extra(r,h,d)
        negligible.append(small)
        margins.update(added)
    assert all(observed<=x+EPS for x in margins.values())
    return {k:'N' if x< -EPS else 'Y' if x>EPS else 'B' for k,x in margins.items()}

data=defaultdict(list)
with gzip.open('inputs/raw.csv.gz','rt') as f:
    for row in csv.DictReader(f):
        data[row['site'],row['stamp'][:10]].append((int(row['degree']),int(row['speed'])))
out=[]
with gzip.open('days.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        if r['k']=='8' and r['c']=='30':
            site,day=r['site'],r['day']
            verdicts=score(data[site,day],r)
            out.append(dict(site=site,day=day,base=r['cap_base'],turn=r['turn'],**verdicts))
if negligible:
    assert len(out)==len(negligible)
    print('negligible',sum(negligible),'days',len(out))
else:
    assert len(out)==3350
with open('release.csv','w') as f:
    w=csv.DictWriter(f,list(out[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(out)
print('site','possible',*verdicts)
for site in ['all']+sorted({r['site'] for r in out}):
    potential=[r for r in out if r['base']=='Y' and site in ('all',r['site'])]
    print(site,len(potential),*[sum(r[key]=='N' for r in potential) for key in verdicts])
print('pairs among count-only possible')
for a,b in combinations(verdicts,2):
    print(a,b,sum(r['base']=='Y' and r[a]==r[b]=='N' for r in out))
print('boundary and false exclusions all days')
for key in verdicts:
    print(key,sum(r[key]=='B' for r in out),sum(r['turn']=='1' and r[key]=='N' for r in out))
