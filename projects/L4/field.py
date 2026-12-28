"""Prespecified masking and certification on UTC station-days."""
import calendar,csv,gzip,io
from collections import defaultdict,Counter
from math import degrees,radians,cos,sin,atan2
from support import Projection,scores,oracle
EPS=1e-7
def vector(records):
    return sum(w*complex(cos(radians(a)),sin(radians(a))) for a,w in records)
def histogram(records,k):
    s=[0]*k
    for a,w in records:
        s[((2*k*a+360)//720)%k]+=1
    return s
def status(x):
    return 'Y' if x>EPS else ('N' if x< -EPS else 'B')
def process(records,k,c):
    if len(records)<16:
        return 'sparse'
    low=[(d,w) for d,w in records if w<=c]
    high=[(d,w) for d,w in records if w>c]
    if not low:
        return 'unchanged'
    if len(high)<6:
        return 'few_retained'
    r=vector(high)
    a=vector(records)
    if min(abs(a),abs(r))<1e-8:
        return 'zero'
    counts=histogram(high,k)
    full=histogram(records,k)
    hidden=histogram(low,k)
    winner=full.index(max(full))
    prev=counts.index(max(counts))
    turn=abs(degrees(atan2((a/r).imag,(a/r).real)))
    direction=degrees(atan2(r.imag,r.real))
    sep=min(abs(winner-prev),k-abs(winner-prev))
    out=dict(n=len(records),masked=len(low),full=winner,retained=prev,
             tie=int(counts.count(max(counts))>1 or full.count(max(full))>1),
             change=int(sep>0),large=int(4*sep>=k),degrees=round(turn,9),turn=int(turn>45))
    for free,tag in [(True,'cap'),(False,'fixed')]:
        weights=[c if free else w for d,w in low]
        offset=abs(r)*cos(radians(135))
        margins=[offset+sum(weights),float('-inf'),float('-inf')]
        for normal in (direction-135,direction+135):
            values=scores(normal,k,free)
            p=Projection(counts,winner,weights,values)
            x=offset+p.maximum()
            y=offset+oracle(hidden,weights,values)
            measured=(a*complex(cos(radians(normal)),-sin(radians(normal)))).real
            assert abs(x-offset-max(p.at(q) for q in range(p.low,p.high+1)))<EPS
            assert margins[0]+EPS>=x and x+EPS>=y and y+EPS>=measured
            margins[1]=max(margins[1],x)
            margins[2]=max(margins[2],y)
        for t,value in zip(('base','mode','oracle'),margins):
            assert not (status(value)=='N' and out['turn'])
            out[tag+'_'+t]=status(value)
            out[tag+'_'+t+'_value']=round(value,9)
    return out
def save(file,rows):
    s=io.StringIO()
    f=csv.DictWriter(s,list(rows[0]),lineterminator='\n')
    f.writeheader()
    f.writerows(rows)
    if file.endswith('.gz'):
        with open(file,'wb') as g:
            g.write(gzip.compress(s.getvalue().encode(),mtime=0))
    else:
        with open(file,'w') as g:
            g.write(s.getvalue())

data=defaultdict(list)
with gzip.open('inputs/raw.csv.gz','rt') as f:
    for row in csv.DictReader(f):
        data[row['site'],row['stamp'][:10]].append((int(row['degree']),int(row['speed'])))
sites=sorted({site for site,day in data})
assert len(sites)==12
year,={int(day[:4]) for site,day in data}
num_days=365+calendar.isleap(year)
cases=[]
audit=[]
for k,c in ((8,30),(8,20),(8,40),(16,30),(9,30)):
    dropped=Counter()
    for (site,day),records in sorted(data.items()):
        r=process(records,k,c)
        if isinstance(r,str):
            dropped[r]+=1
        else:
            cases.append(dict(k=k,c=c,site=site,day=day,**r))
            dropped['eligible']+=1
    dropped['sparse']+=num_days*len(sites)-len(data)
    audit.append(dict(k=k,c=c,**{t:dropped[t] for t in ('sparse','unchanged','few_retained','zero','eligible')}))
save('audit.csv',audit)
save('days.csv.gz',cases)
