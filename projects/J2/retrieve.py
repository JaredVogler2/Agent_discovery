"""Download verified-grid NOAA levels. Retain only derived threshold categories."""
import calendar
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys
from time import sleep
from urllib.request import urlopen
from urllib.parse import urlencode

STATIONS = {'8518750':(3105,2543,1542), '8531680':(2923,2359,1593),
            '8534720':(3470,2914,1403), '8536110':(2964,2398,1659)}
BASE = 'https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?'


def categories(readings, threshold, year, month):
    grid = {date(year,month,day).isoformat(): ['?']*240
            for day in range(1, calendar.monthrange(year,month)[1]+1)}
    seen = set()
    invalid = duplicates = offgrid = 0
    for row in readings:
        when = datetime.fromisoformat(row['t'])
        day = when.date().isoformat()
        if day not in grid or when.second or when.microsecond or when.minute%6:
            offgrid += 1
            continue
        i = when.hour*10+when.minute//6
        if when in seen:
            grid[day][i] = '?'
            duplicates += 1
            continue
        seen.add(when)
        if row['q'] != 'v' or row['f'] != '0,0,0,0' or not row['v']:
            invalid += 1
            continue
        mm = Decimal(row['v'])*1000
        if not mm.is_finite():
            invalid += 1
            continue
        delta = mm-threshold
        code = 0 if delta < -50 else 1 if delta < 0 else 2 if delta == 0 else 3 if delta < 50 else 4
        grid[day][i] = str(code)
    return {day:''.join(v) for day,v in grid.items()}, [invalid,duplicates,offgrid]


def fetch(args):
    root, station, y, m = args
    count = calendar.monthrange(y,m)[1]
    threshold,mhhw,gt = STATIONS[station]
    assert abs(100*(threshold-mhhw-500)-4*gt) <= 200
    url = BASE+urlencode(dict(begin_date=f'{y}{m:02}01', end_date=f'{y}{m:02}{count:02}',
                              station=station, product='water_level', datum='STND',
                              time_zone='gmt', units='metric', format='json', application='J2study'))
    filename = root/f'{station}-{y}-{m:02}.json'
    if filename.exists():
        return json.loads(filename.read_text())
    for delay in (0.8, 5, 20):
        sleep(delay)
        try:
            with urlopen(url,timeout=32) as response:
                payload = response.read()
            record = json.loads(payload)
            if 'data' not in record:
                raise ValueError(str(record)[:160])
            if record['metadata']['id'] != station:
                raise ValueError('Station mismatch')
            break
        except (OSError, ValueError) as exc:
            print(station,y,m,exc,flush=True)
    else:
        return None
    days, quality = categories(record['data'],threshold,y,m)
    meta = [station,y,m,url,datetime.now(timezone.utc).isoformat(),sha256(payload).hexdigest(),
            len(record['data']),*quality]
    filename.write_text(json.dumps([meta,days]))
    print(station,y,m,len(record['data']),flush=True)
    return meta,days


def retrieve(root, years=range(2022,2025)):
    cache = root/'cache'
    cache.mkdir(exist_ok=True,parents=True)
    tasks = [(cache,station,y,m) for y in years
             for station in STATIONS for m in range(1,13)]
    with ThreadPoolExecutor(2) as workers:
        tables = list(workers.map(fetch,tasks))
    if None in tables:
        raise RuntimeError('Rerun to retry incomplete months in same directory')
    with (root/'requests.csv').open('w',newline='') as a, (root/'categories.csv').open('w',newline='') as b:
        requests = csv.writer(a,lineterminator='\n')
        grid = csv.writer(b,lineterminator='\n')
        requests.writerow(['station','year','month','url','retrieved_utc','sha256','readings',
                           'invalid','duplicates','off_grid'])
        grid.writerow(['station','utc_day','codes'])
        for meta,days in tables:
            requests.writerow(meta)
            grid.writerows([meta[0],d,v] for d,v in days.items())


if __name__ == '__main__':
    retrieve(Path(sys.argv[1]), [2025] if sys.argv[2:]==["2025"] else range(2022,2025))
