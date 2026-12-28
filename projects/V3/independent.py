"""Independent dual evaluation of the pooled dispatch bound."""
import pandas as pd
import numpy as np
keys=['plant','epa','unit']
model=pd.read_csv('model.csv',dtype=dict.fromkeys(keys,str))
test=pd.read_csv('test.csv',dtype=dict.fromkeys(keys,str)).merge(model,on=keys,suffixes=('','_train'),validate='many_to_one')
eia=pd.read_csv('eia.csv',dtype={'plant':str})
eia['ym']=100*eia.year+eia.month
eia=eia.groupby(['plant','ym'])[['heat','net']].sum()
for plant,panel in test.groupby('plant'):
    eligible=[]
    for ym,u in panel.groupby('ym'):
        fuel,net=eia.loc[plant,ym]
        G=u.energy.sum()
        H=u.heat.sum()
        cap=u.hours*u.C
        if u.invalid.any() or u.hours.sum()<200 or min(G,H,net)<=0:continue
        if G>cap.sum()*(1+1e-8) or not .8<=net/G<=1.02 or not .95<=fuel/H<=1.05:continue
        target=min(cap.sum(),1.01*G)
        dual=min(t*target+(cap*np.maximum(0,u.b-t)).sum() for t in u.b)
        total=dual+u.hours@u.a+.5*(u.exceptional@(u.a+u.b*u.C))
        eligible.append((ym,.98*H/total))
    ratios=dict(eligible)
    crossings=[m for m,r in eligible if r>1+1e-8]
    doubles=[m for m in crossings if (m+1 if m%100<12 else m+89) in crossings]
    print(plant,len(ratios),len(crossings),len(doubles),round(max(ratios.values(),default=0.),7))

