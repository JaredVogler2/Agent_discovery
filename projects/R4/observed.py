"""Historical gross-head aliasing check. No plant limits or releases are estimated."""
from collections import defaultdict,Counter
import csv,gzip,sys
from decimal import Decimal as D
from datetime import datetime,timezone,timedelta
import calendar

def instant(y):
    return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())*1000

def save(file,rows):
    with open(file+'.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def load(y):
    start=instant(y)
    end=instant(y+1)
    values=defaultdict(set)
    with gzip.open('hourly.csv.gz','rt') as f:
        for key,t,v,q in list(csv.reader(f))[1:]:
            t=int(t)
            if start<=t<=end and t%3600000==0:
                values[key,t].add((D(v) if v else None,int(q) if q else None))
    for key in ('Forebay','Tailwater'):
        hits=[r for (k,_),r in values.items() if k==key]
        print(y,key,len(hits),'conflicts',sum(len(x)>1 for x in hits),
              'quality',sorted(Counter(q for x in hits for _,q in x).items(),key=str))
    return {k:next(iter(z)) for k,z in values.items() if len(z)==1}

def days(values,y,mode):
    def read(k,t):
        v,q=values.get((k,t),(None,None))
        if v is None or not v.is_finite() or not -50<=v<=150:return None
        if mode!='all' and (q is None or q&30 not in (0,2)):return None
        return v
    for t in range(instant(y),instant(y+1),86400000):
        a=[]
        for j in range(25):
            time=t+3600000*j
            f,r=read('Forebay',time),read('Tailwater',time)
            if f is None or r is None:break
            a.append((f-r).quantize(D('.000001')) if mode=='rounded' else f-r)
        if len(a)==25:yield datetime.fromtimestamp(t/1000,timezone.utc).date(),a

def calibrate():
    data=load(2023)
    rows=[]
    for mode in ('base','all','rounded'):
        sample=list(days(data,2023,mode))
        values=sorted(x for date,z in sample for x in z[:-1])
        print(mode,'complete',len(sample))
        for p in (5,10,20):
            rank=(len(values)*p+99)//100
            rows.append(dict(mode=mode,p=p,days=len(sample),rank=rank,benchmark=values[rank-1]))
    save('calibration',rows)

def test():
    cutoffs=list(csv.DictReader(open('calibration.csv')))
    daily=[]
    totals=[]
    for y in (2024,2025):
        data=load(y)
        for mode in ('base','all','rounded'):
            sample=list(days(data,y,mode))
            print(y,mode,'complete',len(sample))
            metrics=[]
            for date,v in sample:
                z=dict(mode=mode,date=date,minimum=min(v),h3=min(v[::3]),h6=min(v[::6]),h24=min(v[::24]),mean=sum(v[:24])/24)
                daily.append(z)
                metrics.append(z)
            for r in cutoffs:
                if r['mode']!=mode:continue
                h=D(r['benchmark'])
                for coarse in ('mean','h24','h6','h3'):
                    for margin in [D('0'),D('.10')]:
                        for omit in range(13):
                            g=[z for z in metrics if z['date'].month!=omit]
                            clear=[z for z in g if z[coarse]>=h]
                            hidden=[h-z['minimum'] for z in clear if z['minimum']<h and h-z['minimum']>=margin]
                            totals.append(dict(year=y,mode=mode,p=r['p'],coarse=coarse,margin=margin,
                                               omit=omit,days=len(g),eligible=len(clear),hidden=len(hidden),
                                               rate=round(len(hidden)/len(clear),6) if clear else '',max_shortfall=max(hidden,default='')))
    save('daily',daily)
    save('observed',totals)

if __name__=='__main__':
    {'calibrate':calibrate,'test':test}[sys.argv[1]]()
