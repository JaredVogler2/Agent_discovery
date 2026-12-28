"""Check independent LP brackets against the continuous nominal solutions."""
import pandas as pd
import numpy as np
data=pd.read_csv('bands.csv').query('scenario=="base"')
grid=pd.read_csv('independent.csv').rename(columns={'face':'normal'})
z=data.merge(grid,on=['idx','normal','bin'],validate='1:1')
assert len(z)==len(grid)==len(data)
violation=np.maximum.reduce([z.low_dual-z.lo,z.lo-z.low_grid,z.high_grid-z.hi,z.hi-z.high_dual])
print('bins',len(z),'maximum distance outside LP bracket',max(0,violation.max()))
diff=z[['low_grid','high_grid']].values-z[['lo','hi']].values
print('maximum absolute bin differences',*np.abs(diff).max(axis=0))
corr=pd.DataFrame(diff*z.weight.values[:,None],index=pd.MultiIndex.from_frame(z[['idx','normal']]))
totals=corr.groupby(level=[0,1]).sum().abs()
print('maximum absolute integrated differences',*totals.max())
print('first 180 and 270',totals.loc[414000].loc[[180,270]])
assert totals.max().max()<1e-4 and violation.max()<1e-7
for name,g in pd.read_csv('power.csv').groupby('scenario'):
    base=g.normal.min()
    p=g[g.normal==base].width.values
    q=g[g.normal==base+90].width.values
    print(name,'S width, paired median, count strictly larger',np.median(p),np.median(p-q),sum(p>q))
