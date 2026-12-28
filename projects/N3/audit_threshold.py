"""Independent integer tenths check of the calibration."""
import csv
from decimal import Decimal
from math import ceil
from collections import Counter
with open("events0.csv") as f:
    rows=list(csv.DictReader(f))
assert len(rows)>=50 and len({r['utc'][:10] for r in rows})==len(rows)
assert all(n==1 for n in Counter((r['pair'],r['kind']) for r in rows).values())
for label in ['change','post']:
    gaps=[]
    for r in rows:
        values=[]
        for j in [1,2,3]:
            temps=[Decimal(r[f't{i}_{j}'])*10 for i in range(6)]
            assert all(int(v)==v for v in temps)
            values.append(int(sum(temps[3:])-(sum(temps[:3]) if label=='change' else 0)))
        values.sort()
        gaps.append(values[1]-values[0])
    print(label,len(gaps),sorted(gaps)[ceil(95*len(gaps)/100)-1])
