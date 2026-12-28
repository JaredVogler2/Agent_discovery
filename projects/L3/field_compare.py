"""After unblinding, compare the frozen field checker to the study output."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import csv
import numpy as np
with redirect_stdout(StringIO()) as stream:
    from field_check import values,base,test,margins,local_runs,intervals
assert stream.getvalue()==Path('field_check.txt').read_text()
daily={}
events={}
for site,s in values.items():
    for panel,a,b in [('all',0,6),('west',0,3),('east',3,6)]:
        x=margins(*[np.array([s[d][a:b] for d in days]) for days in (base,test)])
        cells=x[:,:-1]
        for d,v in zip(test,x,strict=True):
            daily[site,panel,str(d)]=(v[-1],sum(v[:-1]),*v[:-1])
        for cut in (0,10):
            hot=cells>620*cut
            flags=np.array([local_runs(h) for h in hot.T])
            for detector,series in [('mean',x[:,-1]),('pooled',cells.sum(1))]:
                for i,j in intervals(series>620*cut*(b-a)):
                    masks=hot[i:j]@(1<<np.arange(b-a))
                    count=flags[:,i:j].any(1).sum()
                    key=(site,panel,detector,str(cut),str(test[i]))
                    events[key]=(str(test[j-1]),count,int(count==0),
                        int(count==0 and (cells[i:j].sum(1)>620*cut*(b-a)).all()),
                        ' '.join(map(str,masks)))
print(len(daily),len(events))
for site,panel,d,u,v,gaps in list(csv.reader(open('daily.csv')))[1:]:
    assert daily.pop((site,panel,d))==tuple(map(int,[u,v,*gaps.split()]))
for r in csv.DictReader(open('events.csv')):
    if int(r['edge']):continue
    key=tuple(r[k] for k in ('site','panel','detector','cut_centi','start'))
    assert events.pop(key)==(r['end'],int(r['overlap']),int(r['isolated']),int(r['supported']),r['masks'])
assert not daily and not events
