"""Verify NOAA thresholds against the frozen values and local tidal datums."""
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys
from time import sleep
from urllib.request import urlopen
from retrieve import STATIONS


def get(station, product):
    url = f'https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{station}/{product}.json?units=metric'
    sleep(0.7)
    with urlopen(url,timeout=30) as response:
        data = response.read()
    return json.loads(data,parse_float=Decimal),url,sha256(data).hexdigest()


def main(path):
    rows = [['station','threshold_mm','MHHW_mm','GT_mm','epoch','threshold_url',
             'threshold_sha256','datums_url','datums_sha256']]
    for station, expected in STATIONS.items():
        f,fu,fh = get(station,'floodlevels')
        d,du,dh = get(station,'datums')
        assert d['units']=='meters' and d['epoch']=='1983-2001'
        v = {item['name']:item['value'] for item in d['datums']}
        assert v['STND']==0
        actual = tuple(1000*x for x in (f['nos_minor'],v['MHHW'],v['GT']))
        if actual != expected:
            raise ValueError('Threshold or datum change',station,actual,expected)
        rows.append([station,*expected,d['epoch'],fu,fh,du,dh])
    with path.open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
