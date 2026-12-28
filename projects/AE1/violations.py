"""Post-result timing diagnostic, with no event exclusions or cap changes."""
from panel import read,save
from datetime import datetime,timedelta
import csv
from collections import Counter

with open('calibration_caps.csv') as f:caps={r['station']:int(r['cap']) for r in csv.DictReader(f)}
violations=[]
for s,y,data in read('test',[2024,2025]):
    prev=None
    t=datetime(y,1,1)
    cap=caps[s]
    for i,h in enumerate(data):
        if h is None:continue
        if prev is not None and abs(h-data[prev])>cap*(i-prev):
            def stamp(k):return (t+timedelta(minutes=6*k)).isoformat(timespec='minutes')
            violations.append(dict(station=s,start_utc=stamp(prev),end_utc=stamp(i),
                                   ticks=i-prev,before=data[prev],after=h,change=h-data[prev],cap=cap))
        prev=i
save('violations',violations)
print('by interval end date UTC',sorted(Counter(r['end_utc'][:10] for r in violations).items()))
print('first and last interval across all dates',min(r['start_utc'] for r in violations),
      max(r['end_utc'] for r in violations))
