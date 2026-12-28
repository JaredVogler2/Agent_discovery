"""Read the source in memory and retain only counts of anonymous date categories."""
import csv
import hashlib
import io
from collections import Counter
from datetime import date
from urllib.request import urlopen

URL='https://raw.githubusercontent.com/lydiaPenglish/echPhenology/27fbef5aadfbb9ca1d52b206103d4c45291caffa/data-raw/exPt1Phenology.csv'
SHA='5ffd23d1f4b92014ebe1bf21be6137ed191cac1e7dc0bb1b4d5e2cf824767bd1'
YEARS=tuple(y for y in range(2005,2018) if y!=2010)
SCHEDULES={'early':(1,8,15),'late':(16,23,30),'weekly_early':(1,8,15,22),'weekly_late':(7,14,21,28)}
VISITS={name:tuple(base+d-1 for base in (0,30,61) for d in days) for name,days in SCHEDULES.items()}


def midpoint(box):
    x,X,y,Y=box
    return (x+X)//2,(y+Y)//2


def observed(interval,visits):
    x,y=interval
    active=[t for t in visits if x<=t<=y]
    return (active[0],active[-1]) if active else (-1,-1)


def save(name,header,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def prepare():
    with urlopen(URL,timeout=30) as f:
        payload=f.read()
    if hashlib.sha256(payload).hexdigest()!=SHA:
        raise ValueError('Unexpected input checksum')
    reader=csv.DictReader(io.StringIO(payload.decode('utf-8')))
    stats={y:Counter() for y in YEARS}
    totals=Counter()
    seen=set()
    for r in reader:
        year=int(r['phenYear'])
        if year not in YEARS:
            continue
        count=stats[year]
        count['total']+=1
        key=tuple(r.values())
        if key in seen:
            count['duplicate']+=1
            continue
        seen.add(key)
        try:
            dates=tuple(date.fromisoformat(r[f]) for f in ('startDtEarly','startDtLate','endDtEarly','endDtLate'))
        except ValueError:
            count['unparsed']+=1
            continue
        box=tuple((d-date(year,6,1)).days for d in dates)
        if min(box)<0 or max(box)>=92:
            count['outside']+=1
        elif sorted(box)!=list(box):
            count['unordered']+=1
        else:
            count['retained']+=1
            totals[year,box]+=1
    fields='total duplicate unparsed outside unordered retained'
    save('selection.csv','year '+fields,((y,*(c[t] for t in fields.split())) for y,c in stats.items()))
    save('date_counts.csv','year start_min start_max end_min end_max heads',
         ((y,*box,n) for (y,box),n in sorted(totals.items())))
    masks=Counter()
    for (y,box),n in totals.items():
        for tag,visits in VISITS.items():
            masks[y,tag,*observed(midpoint(box),visits)]+=n
    save('masked.csv','year schedule first last heads',((*key,n) for key,n in sorted(masks.items())))


if __name__=='__main__':
    prepare()
