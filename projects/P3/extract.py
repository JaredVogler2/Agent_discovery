"""Rebuild the P3 ratings from public US EIA-860 solar and storage tabs."""
from collections import defaultdict, Counter
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from urllib.request import urlretrieve
from zipfile import ZipFile
import openpyxl

URL='https://www.eia.gov/electricity/data/eia860/'
COUPLING=['AC Coupled','DC Coupled','DC Tightly Coupled','Independent']


def val(x):
    if x is None:
        return ''
    if isinstance(x,float) and x.is_integer():
        return str(int(x))
    return str(x).strip().upper()


def records(z,chapter,mover):
    file, = [s for s in z.namelist() if s.startswith(chapter+'_')]
    wb = openpyxl.load_workbook(BytesIO(z.read(file)),read_only=True,data_only=True)
    rows = wb['Operable'].iter_rows(min_row=2,values_only=True)
    headers = next(rows)
    d = defaultdict(list)
    for row in rows:
        r = dict(zip(headers,map(val,row)))
        if r['Status']=='OP' and r['Prime Mover']==mover:
            assert r['Plant Code'] and r['Generator ID']
            d[r['Plant Code']].append(r)
    wb.close()
    return d


def extract(cache,year,out,log):
    url = URL+('archive/' if year==2024 else '')+f'xls/eia860{year}.zip'
    p = cache/f'{year}.zip'
    if not p.exists():
        urlretrieve(url,p)
    print(year,url,sha256(p.read_bytes()).hexdigest(),file=log)
    with ZipFile(p) as z:
        solar = records(z,'3_3','PV')
        battery = records(z,'3_4','BA')
    print('PV plants',len(solar),'BA plants',len(battery),file=log)
    shared = sorted(set(solar)&set(battery),key=int)
    print('shared codes',len(shared),file=log)
    counts = Counter()
    for plant in shared:
        if len(solar[plant])!=1 or len(battery[plant])!=1:
            counts['multiple units']+=1
            continue
        s,b = solar[plant][0],battery[plant][0]
        types = [k for k in COUPLING if b[k]=='Y']
        if len(types)!=1:
            counts['unknown/ambiguous coupling']+=1
            continue
        typ, = types
        if typ not in COUPLING[1:3]:
            counts[typ]+=1
            continue
        if b['Direct Support of Another Unit']!='Y':
            counts[typ+' no direct support flag']+=1
            continue
        if (plant,s['Generator ID'])!=(b['Direct Support Plant ID 1'],b['Direct Support Gen ID 1']):
            counts[typ+' first link mismatch']+=1
            continue
        if any(b[f'Direct Support {kind} ID {i}'] for kind in ['Plant','Gen'] for i in [2,3]):
            counts[typ+' other links']+=1
            continue
        ratings = [s['Nameplate Capacity (MW)'],s['DC Net Capacity (MW)'],
                   b['Nameplate Capacity (MW)'],b['Maximum Charge Rate (MW)'],
                   b['Maximum Discharge Rate (MW)'],b['Nameplate Energy Capacity (MWh)']]
        try:
            x = list(map(float,ratings))
        except ValueError:
            counts[typ+' missing ratings']+=1
            continue
        if min(x)<=0 or max(x[2:5])>x[0]:
            counts[typ+' outside rating bounds']+=1
            continue
        counts[typ+' eligible']+=1
        out.writerow([year,plant,s['Generator ID'],b['Generator ID'],typ,*ratings])
    assert sum(counts.values())==len(shared)
    for k,v in sorted(counts.items()):
        print(k,v,file=log)


if __name__=='__main__':
    root=Path(sys.argv[1])
    root.mkdir(parents=True,exist_ok=True)
    with open('ratings.csv','w') as f, open('audit.txt','w') as log:
        out=csv.writer(f)
        out.writerow('year plant pv_id battery_id coupling A D B C R E'.split())
        for year in (2025,2024):
            extract(root,year,out,log)
