"""Integer mm heights relative to NOS minor threshold."""
from datetime import date,timedelta
from itertools import groupby
from calendar import isleap
from retrieve import STATIONS
import gzip,csv

def read(file,years):
    seen=set()
    with gzip.open(file+'.csv.gz','rt') as src:
        for (s,y),rows in groupby(csv.DictReader(src),lambda r:(r['station'],int(r['utc_day'][:4]))):
            start=date(y,1,1)
            data=[]
            for i,r in enumerate(rows):
                assert start+timedelta(days=i)==date.fromisoformat(r['utc_day'])
                grid=[int(x) if x!='?' else None for x in r['delta_mm'].split()]
                assert len(grid)==240
                data.extend(grid)
            assert (s,y) not in seen and len(data)==240*(365+isleap(y))
            seen.add((s,y))
            yield s,y,data
    assert seen=={(s,y) for s in STATIONS for y in years}

def coverage(data,cap=None):
    prev=None
    n=adj=bound=step=bad=bad_gap=0
    for i,x in enumerate(data):
        if x is None:continue
        n+=1
        if prev is not None:
            k=i-prev
            d=abs(x-data[prev])
            b=(d+k-1)//k
            bound=max(bound,b)
            if k==1:
                adj+=1
                step=max(step,d)
                bad+=int(cap is not None and b>cap)
            else:
                bad_gap+=int(cap is not None and b>cap)
        prev=i
    return dict(total=len(data),valid=n,intact_steps=adj,max_intact=step,minimum_cap=bound,
                intact_violations=bad,gap_violations=bad_gap,coverage_ok=int(n*20>=19*len(data)))

def save(file,rows):
    with open(file+'.csv','w') as out:
        writer=csv.DictWriter(out,rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    rows=[]
    for s,y,data in read('calibration',[2023]):
        c=coverage(data)
        del c['intact_violations'],c['gap_violations']
        cap=max(10,10*((c['minimum_cap']+7)//8))
        rows.append(dict(station=s,year=y,**c,cap=cap))
    save('calibration_caps',rows)
