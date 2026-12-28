"""Build 250 m reference profiles and retain all exclusions."""
from collections import defaultdict
from fractions import Fraction
from bisect import bisect_right
import csv,gzip
from retrieve import dates,stations

levels=range(6000,22001,250)
def profile(observations):
    t=defaultdict(list)
    for line in observations:
        z=int(line[16:21]);v=int(line[22:27])
        if z in (-8888,-9999) or v in (-8888,-9999):continue
        t[z].append(v)
    heights=sorted(t)
    if not t or heights[0]>6000 or heights[-1]<22000:
        return 'unbracketed',len(t),'',[]
    gap=max(y-x for x,y in zip(heights,heights[1:]) if y>6000 and x<22000)
    if gap>3500:return 'large_gap',len(t),gap,[]
    value={z:Fraction(sum(vals)*10,len(vals)) for z,vals in t.items()}
    grid=[]
    for z in levels:
        if z in t:
            u=value[z]
        else:
            j=bisect_right(heights,z)
            a,b=heights[j-1:j+1]
            u=((b-z)*value[a]+(z-a)*value[b])/(b-a)
        grid.append(round(u))
    return 'eligible',len(t),gap,grid

if __name__=='__main__':
    raw={}
    with gzip.open('raw.txt.gz','rt',encoding='ascii') as f:
        for h in f:
            key=h[1:12],h[13:23].replace(' ','-')
            assert key not in raw and h[24:26]=='00'
            raw[key]=[next(f) for i in range(int(h[32:36]))]
    with open('profiles.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['station','date','status','heights','gap_m','grid_centi_C'])
        for station in stations:
            for d in dates:
                key=station,str(d)
                info=profile(raw[key]) if key in raw else ('missing',0,'',[])
                w.writerow([*key,*info[:-1],' '.join(map(str,info[-1]))])
