"""Optional source cross-check. NOAA revises historical files. Output to stdout."""
from collections import defaultdict
import csv, sys
from datetime import date,timedelta
from hashlib import sha256
from io import StringIO
from urllib.request import urlopen

base='https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/'
with open('inputs/years.csv') as f:
    groups=defaultdict(dict)
    for row in csv.DictReader(f):
        groups[row['station']][int(row['year'])]=row['categories']
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['station','sha256','complete','accepted_days','changed_years','error'])
for station,years in groups.items():
    try:
        with urlopen(base+station+'.csv',timeout=30) as r:
            raw=r.read()
    except OSError as err:
        out.writerow([station,'','','','',str(err)])
        continue
    values=defaultdict(list)
    for rec in csv.DictReader(StringIO(raw.decode())):
        dt=date.fromisoformat(rec['DATE'])
        if dt.year not in years:
            continue
        assert rec['STATION']==station
        m,q,s=(rec['PRCP_ATTRIBUTES']+',,,').split(',')[:3]
        vol=int(rec['PRCP'].strip() or -1)
        v = None
        if not q and s and vol>=0 and m in ('','A','B','C','D','E','F','G','T'):
            v = '0' if m=='T' else str(int(vol>0)+int(vol>=10))
        values[dt].append(v)
    mismatches=[]
    days=complete=0
    for yr,series in sorted(years.items()):
        day=date(yr,1,1)
        data=[]
        while day.year==yr:
            records=values[day]
            if len(records)==1 and records[0] is not None:
                data.append(records[0])
            day+=timedelta(days=1)
        text=''.join(data) if len(data)==(day-date(yr,1,1)).days else ''
        days+=len(text)
        complete+=bool(text)
        if text!=series:
            mismatches.append(yr)
    out.writerow([station,sha256(raw).hexdigest(),complete,days,' '.join(map(str,mismatches)),''])
