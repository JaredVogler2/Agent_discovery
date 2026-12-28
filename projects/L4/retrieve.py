"""Online optional regeneration of FM-15 hourly input. Python standard library."""
import calendar,sys,csv,gzip,io,hashlib,datetime,time
from pathlib import Path
from urllib.request import urlopen
from collections import Counter
stations=dict(zip('KMIA KATL KDFW KPHX KLAX KSFO KBOS KORD KDEN KMSP KSEA KJFK'.split(),
                  '72202012839 72219013874 72259003927 72278023183 72295023174 72494023234 72509014739 72530094846 72565003017 72658014922 72793024233 74486094789'.split(),strict=True))
year=int(sys.argv[3]) if len(sys.argv)>3 else 2023
assert year in (2023,2024)
hours_total=(365+calendar.isleap(year))*24
out=Path(sys.argv[1])
out.mkdir(exist_ok=False)
cache=Path(sys.argv[2])
cache.mkdir(exist_ok=True)
def save(name,rows):
    s=io.StringIO()
    w=csv.DictWriter(s,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    if name.endswith('.gz'):
        (out/name).write_bytes(gzip.compress(s.getvalue().encode(),mtime=0))
    else:
        (out/name).write_text(s.getvalue())

def get(url,path):
    for attempt in range(3):
        try:
            data=urlopen(url,timeout=90).read()
            assert data.startswith(b'"STATION"') or data.startswith(b'STATION'),data[:60]
            path.write_bytes(data)
            return
        except Exception as exc:
            print(path,exc,flush=True)
            if attempt<2:
                time.sleep(5*(attempt+1))
    raise RuntimeError(url)

obs=[]
sources=[]
for code,key in stations.items():
    url=f'https://noaa-global-hourly-pds.s3.amazonaws.com/{year}/'+key+'.csv'
    file=cache/(key+'.csv')
    if not file.exists():
        get(url,file)
    data=file.read_bytes()
    count=Counter()
    hours={}
    for row in csv.DictReader(io.StringIO(data.decode('utf-8-sig'))):
        assert row['STATION']==key and row['DATE'].startswith(f'{year}-')
        count['rows']+=1
        if row['REPORT_TYPE'].strip()!='FM-15':
            count['other']+=1
            continue
        d,qd,kind,s,qs=row['WND'].split(',')
        if kind!='N' or not(1<=int(d)<=360 and 1<=int(s)<=900):
            count['invalid']+=1
            continue
        if qd not in '15' or qs not in '15' or len(qd)!=1 or len(qs)!=1:
            count['qc']+=1
            continue
        stamp=row['DATE']
        hour=stamp[:13]
        if hour in hours:
            count['duplicate']+=1
            if stamp<=hours[hour]['stamp']:
                continue
        hours[hour]=dict(site=code,stamp=stamp,degree=int(d),speed=int(s),qd=qd,qs=qs)
    obs.extend(hours[k] for k in sorted(hours))
    metrics={k:count[k] for k in ['rows','other','invalid','qc','duplicate']}
    assert metrics['rows']==len(hours)+sum(list(metrics.values())[1:])
    sources.append(dict(site=code,url=url,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),**metrics,
                        kept=len(hours),missing=hours_total-len(hours)))
    print(code,len(hours),flush=True)
save('manifest.csv',sources)
save('raw.csv.gz',obs)
