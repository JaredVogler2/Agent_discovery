"""Assemble climate panels using only the registered months."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta
from decimal import Decimal as D
from statistics import median
from pathlib import Path
import csv,hashlib,subprocess,sys
from blind import FIELDS

STATIONS=[('72238','AL_Gadsden_19_N'),('72433','TN_Crossville_7_NW')]
ROOT='https://www.ncei.noaa.gov/pub/data/uscrn/products/'
CACHE=Path('scratch')
CACHE.mkdir(exist_ok=True)
DELTA=timedelta(minutes=5)
def fetch(url):
    p=CACHE/Path(url).name
    if not p.exists():p.write_bytes(subprocess.check_output(['curl','-fsSL','--retry','3','--retry-all-errors','--max-time','90',url]))
    raw=p.read_bytes()
    return [url,hashlib.sha256(raw).hexdigest()]

def save(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)

def get(part,original=False):
    ident,station=STATIONS[part]
    urls=[]
    for year in ((2023,2024,2025) if original else (2017,2018,2019)):
        urls.append(ROOT+f'subhourly01/{year}/CRNS0101-05-{year}-{station}.txt')
        for m in range(4,10):
            urls.append(ROOT+f'gsrn/history/W_GSRN_KWBC_20261101100001_I_{ident}_{year}{m:02d}01000000_{year}{m+1:02d}01000000.csv')
    with ThreadPoolExecutor(3) as ex:save('failed-inputs' if original else f'inputs{part}',['url','sha256'],ex.map(fetch,urls))
    climate={}
    temp={}
    for url in urls:
        with open(CACHE/Path(url).name) as f:
            if url.endswith('csv'):
                for r in csv.DictReader(f):
                    time=r['ObsTime']
                    assert time not in temp and r['WMOBlkStaNum']==ident
                    temp[time]=[D(r[k] or 'NaN') for k in ('Temp1','Temp2','Temp3')]
            else:
                for line in f:
                    row=line.split()
                    time=row[1]+row[2]
                    if not '04'<=time[4:6]<='09' and time[4:]!='10010000':continue
                    assert time not in climate
                    climate[time]=D(row[8]),D(row[9]),int(row[10]),int(row[11])
    return temp,climate

def validate(part,temp,climate,original=False):
    expected=3*183*288
    def valid(x):return x.is_finite() and -40<=x<=55
    report=[]
    best=-1
    for shift in [D('0'),D('273.15')]:
        rows={}
        dif=[]
        counts=[0]*3
        for time,raw in temp.items():
            if time not in climate:continue
            x,r,s,q=climate[time]
            z=[v-shift for v in raw]
            if not valid(x) or not all(map(valid,z)):continue
            if all(abs(v-x)<=2 for v in z):
                dif.append(abs(sum(z)/3-x))
                for i in range(3):counts[i]+=int(z[i]!=z[i-1])
            if q==0 and -30<=s<=1500 and 0<=r<=100:
                dt=datetime.strptime(time,'%Y%m%d%H%M')
                rows[dt]=z+[r,s]
        med=median(dif) if dif else D('Infinity')
        report.append([shift,expected,len(temp),len(dif),med,*counts,len(rows)])
        if len(dif)>best:
            selected=rows
            offset=shift
            best=len(dif)
            passes=med<=D('.15') and min(counts)*100>=best and 5*best>=4*expected
    save('failed-quality' if original else f'quality{part}',('subtract expected received validated median_diff neq13 neq21 neq32 weather_ok').split(),report)
    print(report,flush=True)
    assert passes
    if part:
        with open('quality0.csv') as f:assert str(offset)==max(csv.DictReader(f),key=lambda r:int(r['validated']))['subtract']
    return selected

def events(part,records,original=False):
    wet={}
    dry={}
    for t in sorted(records):
        if not 14<=t.hour<=21:continue
        times=[t+h*DELTA for h in range(-12,6)]
        if any(x not in records for x in times):continue
        rain=[records[x][3] for x in times]
        if any(rain[:12]):continue
        light=sum(records[t+h*DELTA][4] for h in range(3))
        if rain[12]>=D('.2'):wet.setdefault(t.date(),(t,light))
        elif not any(rain) and light<=900:dry[t]=light
    used=set()
    rows=[]
    n=0
    for day,(t,a) in sorted(wet.items()):
        candidates=[t+timedelta(days=k) for k in range(-30,31)]
        choices=[(abs(dry[w]-a),abs(w-t),w) for w in candidates if w.year==t.year and w in dry and
                 w.date() not in wet and w.date() not in used]
        if not choices:continue
        _,_,w=min(choices)
        used.add(w.date())
        n+=1
        for kind,x,light in [('rain',t,a),('dry',w,dry[w])]:
            data=[v for h in range(-3,3) for v in records[x+h*DELTA][:3]]
            rows.append([n,kind,x.isoformat(),records[x][3],light,*data])
    print('wet days, matched',len(wet),n,flush=True)
    save('failed-events' if original else f'events{part}',['pair','kind','utc','rain_mm','solar_sum3',*FIELDS],rows)
    save('failed-coverage' if original else f'coverage{part}',['date','onset'],[[day,t.isoformat()] for day,(t,_) in sorted(wet.items())])
    if original:assert n==0
    else:assert n>=25

def hourly(part,climate):
    station=STATIONS[part][1]
    urls=[ROOT+f'hourly02/{y}/CRNH0203-{y}-{station}.txt' for y in range(2017,2020)]
    save(f'hourly{part}', ['url','sha256'],map(fetch,urls))
    n=ok=wet=agree=0
    for url in urls:
        for row in (CACHE/Path(url).name).read_text().splitlines():
            v=row.split()
            time=v[1]+v[2]
            if not '04010000'<time[4:]<='10010000':continue
            h=datetime.strptime(time,'%Y%m%d%H%M')
            p=D(v[12])
            if not 0<=p<=1200:continue
            try:bins=[climate[(h-j*DELTA).strftime('%Y%m%d%H%M')][1] for j in range(12)]
            except KeyError:continue
            if not all(0<=v<=100 for v in bins):continue
            a=sum(bins)
            correct=abs(a-p)<=D('.1')
            n+=1
            ok+=int(correct)
            if max(a,p)>0:
                wet+=1
                agree+=int(correct)
    print('possible complete agree wet wet_agree',183*24*3,n,ok,wet,agree)
    assert n>=.9*183*24*3 and ok>=.95*n and wet>=100 and agree>=.90*wet

if __name__=='__main__':
    if sys.argv[1]=='original':
        events(0,validate(0,*get(0,True),original=True),True)
    else:
        k=int(sys.argv[1])
        temp,climate=get(k)
        hourly(k,climate)
        events(k,validate(k,temp,climate))
