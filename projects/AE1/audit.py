"""Check station datum, request coverage, attrition, and daily grid counts."""
import csv,calendar,gzip
from collections import Counter

with open('metadata.csv') as f:
    stations={}
    for r in csv.DictReader(f):
        if not r['threshold']:continue
        assert r['epoch']=='1983-2001'
        diff=100*(int(r['threshold'])-int(r['MHHW'])-500)-4*int(r['GT'])
        assert abs(diff)<=200
        stations[r['station']]=diff
print('threshold minus NOAA formula in hundredths of mm',stations)
for label,years in [('calibration',[2023]),('test',[2024,2025])]:
    kept=Counter()
    with gzip.open(label+'.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            y,m,_=map(int,r['utc_day'].split('-'))
            key=r['station'],y,m
            kept[key]+=sum(t!='?' for t in r['delta_mm'].split())
    assert set(kept)=={(s,y,m) for s in stations for y in years for m in range(1,13)}
    totals=Counter()
    with open(label+'_requests.csv') as f:
        for r in csv.DictReader(f):
            key=r['station'],int(r['year']),int(r['month'])
            valid=kept.pop(key)
            total=calendar.monthrange(*key[1:])[1]*240
            assert not int(r['duplicates']) and not int(r['off_grid'])
            assert int(r['readings'])-int(r['invalid'])==valid
            totals.update(expected=total,valid=valid,unavailable=total-int(r['readings']),rejected=int(r['invalid']))
    assert not kept
    print(label,dict(totals))
