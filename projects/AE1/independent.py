"""Independent daily-grid audit of step limits."""
import pandas as pd
import numpy as np
import math

def panels(name):
    df=pd.read_csv(name+'.csv.gz',parse_dates=['utc_day'])
    for (s,y),g in df.groupby(['station',df.utc_day.dt.year]):
        dates=pd.date_range(f'{y}-01-01',f'{y}-12-31')
        assert (g.utc_day.values==dates.values).all()
        h=np.fromstring(' '.join(g.delta_mm).replace('?','nan'),sep=' ')
        assert h.size==240*len(dates)
        idx=np.flatnonzero(np.isfinite(h))
        limit=math.ceil(np.max(abs(np.diff(h[idx]))/np.diff(idx)))
        yield s,y,h,len(idx),limit

caps=pd.read_csv('calibration_caps.csv').set_index('station')
for s,y,h,n,r in panels('calibration'):
    cap=max(10,math.ceil(r/8)*10)
    assert (n,r,cap)==tuple(caps.loc[s,['valid','minimum_cap','cap']])
    print(s,n,r,cap)
