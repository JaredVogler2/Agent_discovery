"""Retrieve public USGS event records. Use a fresh output directory."""
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from io import StringIO
from pathlib import Path
from time import sleep
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen
import sys

ANCHORS = [
    ('El Mayor','2010-04-04T22:42',32.28,-115.30),
    ('Napa','2014-08-24T10:22',38.22,-122.31),
    ('Ridgecrest','2019-07-06T03:21',35.77,-117.60),
    ('Antelope','2021-07-08T22:51',38.51,-119.50),
    ('Ferndale','2022-12-20T10:36',40.53,-124.42),
    ('Mendocino','2024-12-05T18:46',40.37,-125.02)
]
API = 'https://earthquake.usgs.gov/fdsnws/event/1/query?'


def query(start,end,lat,lon,log):
    url = API+urlencode(dict(format='csv',starttime=start.isoformat(),endtime=end.isoformat(),
                             latitude=lat,longitude=lon,maxradiuskm=100,
                             eventtype='earthquake',orderby='time-asc'))
    for delay in (.6,2,8):
        sleep(delay)
        try:
            with urlopen(url,timeout=45) as response:
                raw = response.read()
            rows = list(csv.DictReader(StringIO(raw.decode('utf-8-sig'))))
            if len(rows)<20000:
                log.writerow([url,datetime.now(timezone.utc).isoformat(),sha256(raw).hexdigest(),len(rows)])
                return [r for r in rows if start <= datetime.fromisoformat(r['time']).replace(tzinfo=None)<end]
            break
        except HTTPError as e:
            detail = e.read().decode('utf8','ignore')
            if '20000' in detail or '20,000' in detail:
                break
            if delay==8:
                raise
        except OSError:
            if delay==8:
                raise
    if end-start<timedelta(hours=1):
        raise ValueError('Exceeded count even in a small interval')
    mid = start+(end-start)/2
    return query(start,mid,lat,lon,log)+query(mid,end,lat,lon,log)


def main(root):
    root.mkdir(exist_ok=False)
    with (root/'events.csv').open('w',newline='') as f,(root/'requests.csv').open('w',newline='') as g:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['sequence','week','id','time','latitude','longitude','mag','magType','net','status','decision'])
        log = csv.writer(g,lineterminator='\n')
        log.writerow(['url','retrieved_utc','sha256','raw_count'])
        for label,anchor,lat,lon in ANCHORS:
            seen = set()
            for week in (1,2):
                start = datetime.fromisoformat(anchor)+timedelta(days=7*(week-1))
                rows = query(start,start+timedelta(days=7),lat,lon,log)
                for r in rows:
                    assert r['type']=='earthquake' and r['time'].endswith('Z')
                    decision = 'ok'
                    if r['id'] in seen:
                        decision = 'duplicate'
                    else:
                        seen.add(r['id'])
                        try:
                            if not Decimal(r['mag']).is_finite():
                                decision = 'invalid'
                        except InvalidOperation:
                            decision = 'invalid'
                    out.writerow([label,week,*[r[k] for k in ('id','time','latitude','longitude','mag',
                                                            'magType','net','status')],decision])
                print(label,week,len(rows),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))
