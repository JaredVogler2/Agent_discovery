"""Compare screened values against NOAA's station CSV distribution."""
from collections import defaultdict
from datetime import date
from hashlib import sha256
from io import StringIO
from urllib.request import urlopen
import csv,sys

base='https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/'
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['station','sha256','dates','accepted','changed_eligibility','changed_temperature','error'])
for path in sys.argv[1:]:
    expected=defaultdict(dict)
    with open(path) as f:
        for row in csv.DictReader(f):
            day=date.fromisoformat(row['date'])
            assert (day-date(day.year,6,1)).days==int(row['offset'])
            series=expected[row['station']]
            assert day not in series
            series[day]=int(row['TMAX']) if row['status']=='ok' else None
    for site,series in expected.items():
        assert len(series)==4700
        try:
            with urlopen(base+site+'.csv',timeout=40) as resp:
                raw=resp.read()
        except OSError as e:
            out.writerow([site,'','','','','',str(e)])
            continue
        actual=defaultdict(list)
        for row in csv.DictReader(StringIO(raw.decode())):
            day=date.fromisoformat(row['DATE'])
            if day not in series: continue
            assert row['STATION']==site
            m,q,s=(row['TMAX_ATTRIBUTES']+',,,').split(',')[:3]
            value=int(row['TMAX'].strip() or -9999)
            usable=m in ('H','') and not q and s and value!=-9999
            actual[day].append(value if usable else None)
        flags=diff=accepted=0
        for day,original in series.items():
            copy=actual[day][0] if len(actual[day])==1 else None
            accepted+=copy is not None
            if (original is None)!=(copy is None): flags+=1
            elif original!=copy: diff+=1
        out.writerow([site,sha256(raw).hexdigest(),len(series),accepted,flags,diff,''])
        sys.stdout.flush()
