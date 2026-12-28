"""Rebuild the calibration from source rows by time-indexed shifts and linear regression."""
import numpy as np
import pandas as pd

ids=['plant','epa','unit']
model=pd.read_csv("model.csv",dtype=dict.fromkeys(ids,str))
cols=['hours','mw','heat']
raw=pd.read_csv("hourly.csv.gz",dtype=dict.fromkeys(ids,str))
pre=raw.loc[raw.stamp<2022010100].merge(model[ids],on=ids,validate="many_to_one")
pre["time"]=pd.to_datetime(pre.stamp,format="%Y%m%d%H")
for _,row in model.iterrows():
    mask=(pre[ids]==row[ids]).all(axis=1)
    g=pre.loc[mask].set_index("time").sort_index()
    t=g.hours.fillna(0)
    bad=(~t.between(0,1))|(t.gt(0)&g.heat.isna())|g.mw.lt(0)|g.heat.lt(0)|g.index.duplicated(False)
    month=g.stamp//10000
    ok=(~bad.groupby(month).transform("any"))&((t*g.mw).groupby(month).transform("sum")>0)
    full=g.index[t==1]
    normal=ok&(t==1)&g.mw.gt(0)&g.heat.gt(0)
    for lag in (1,2):
        normal &= (g.index-pd.Timedelta(hours=lag)).isin(full)
    x=g.mw[normal].to_numpy()
    y=g.heat[normal].to_numpy()
    b=np.clip(np.linalg.lstsq(np.column_stack([np.ones(len(x)),x]),y,rcond=None)[0][1],5,12) if np.ptp(x) else 8
    a=max(0,np.quantile(y-b*x,.99,method="inverted_cdf"))
    capacity=g.mw[ok&(t.gt(0)|g.heat.gt(0))].max()*1.05
    assert len(x)==row.n_normal and month[ok].nunique()==row.n_months
    np.testing.assert_allclose([a,b,capacity],[row.a,row.b,row.C],rtol=1e-10,atol=1e-8)
print("verified units, plants, normal hours",len(model),model.plant.nunique(),int(model.n_normal.sum()))
