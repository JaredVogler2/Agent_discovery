"""Read a GHCN-Daily TMAX subset and screen dates by the H3 protocol."""
import csv
import hashlib
from collections import Counter, defaultdict
from datetime import date, timedelta, datetime, timezone
from pathlib import Path
import sys
import time
from urllib.request import urlopen

SITES = ['USW000'+s for s in ('12842','13743','13968','13994','14739','24127','24229','94846')]
SECOND = ['USW000'+s for s in ('03947','13874','14733','23155','23185','24131','93819','94847')]
BASE = 'https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/'


def parse(data, st):
    by_date = defaultdict(list)
    for line in data.decode('ascii').splitlines():
        if line[17:21]!='TMAX':
            continue
        assert line[:11]==st and len(line)>=269
        y,m = int(line[11:15]),int(line[15:17])
        if not 1981<=y<=2025 or m not in range(5,10):
            continue
        for i in range(31):
            offset = 21+8*i
            by_date[y,m,i+1].append(line[offset:offset+8])
    for y in range(1981,2026):
        for day in range(-7 if y<=2020 else 0,99 if y<=2020 else 92):
            d = date(y,6,1)+timedelta(days=day)
            cells = by_date[d.year,d.month,d.day]
            code = ''
            value = ''
            if len(cells)!=1:
                status = 'absent' if not cells else 'duplicate'
            else:
                item = cells[0]
                value = int(item[:5])
                code = item[5:].replace(' ','_')
                status = ('missing' if value==-9999 else 'quality' if item[6]!=' '
                          else 'source' if item[7]==' ' else 'measurement' if item[5] not in ' H'
                          else 'ok')
            yield st,d.isoformat(),day,value,code,status


def main(path, sites=SITES):
    path.mkdir(parents=True,exist_ok=False)
    with (path/'days.csv').open('w',newline='') as a,(path/'requests.csv').open('w',newline='') as b:
        days = csv.writer(a,lineterminator='\n')
        sources = csv.writer(b,lineterminator='\n')
        days.writerow(['station','date','offset','TMAX','MQS','status'])
        sources.writerow(['station','url','retrieved_utc','last_modified','sha256'])
        for st in sites:
            url = BASE+st+'.dly'
            for delay in (0.5,3,12):
                time.sleep(delay)
                try:
                    with urlopen(url,timeout=40) as response:
                        data = response.read()
                    break
                except OSError:
                    if delay==12:
                        raise
            sources.writerow([st,url,datetime.now(timezone.utc).isoformat(),
                              response.headers.get('Last-Modified',''),hashlib.sha256(data).hexdigest()])
            records = list(parse(data,st))
            assert len(records)==40*106+5*92 and any(item[-1]=='ok' for item in records)
            days.writerows(records)
            print(st,Counter(item[-1] for item in records),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]),SECOND if sys.argv[2:]==['second'] else SITES)
