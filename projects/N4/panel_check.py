"""Post-result EPA extraction and hourly coverage audit."""
from pathlib import Path
from hashlib import sha256
import sys
import pandas as pd

for year in range(2021,2025):
    panel='holdout' if year==2024 else 'development'
    archive=Path(sys.argv[1])/f'daily_88101_{year}.zip'
    assert sha256(archive.read_bytes()).hexdigest() in Path(panel+'-audit.txt').read_text()
    cols='State Code|County Code|Site Num|POC|Date Local|Sample Duration|Pollutant Standard|Units of Measure|Observation Percent|Arithmetic Mean|Observation Count|Event Type'.split('|')
    df=pd.read_csv(archive,usecols=cols,keep_default_na=False)
    df['site']=['%02d-%03d-%04d'%z for z in zip(df['State Code'],df['County Code'],df['Site Num'])]
    df['day']=pd.to_datetime(df['Date Local']).dt.dayofyear-1
    df=df.loc[(df['State Code']<=56)&~df['State Code'].isin([2,15])&
              df['Event Type'].isin(['None','Included','No Events','Events Included'])&
              (df.day<336)&(df['Units of Measure']=='Micrograms/cubic meter (LC)')].copy()
    df['block']=df.day//42
    df['pos']=df.day%42
    key=['site','POC','block','pos']
    hourly=df[df['Sample Duration']=='1 HOUR'].copy()
    assert not (hourly['Pollutant Standard']=='PM25 24-hour 2012').any()
    w=df[(df['Pollutant Standard']=='PM25 24-hour 2012')&
         (df['Sample Duration']=='24-HR BLK AVG')&(df['Observation Percent']>=75)]
    w=w[key+['Arithmetic Mean']].drop_duplicates().drop_duplicates(key,keep=False)
    blocks=w.pivot(index=key[:-1],columns='pos',values='Arithmetic Mean').dropna()
    num=blocks.groupby(level=['site','POC']).size().reset_index(name='count')
    chosen=num[num['count']>=4].sort_values(['count','POC'],ascending=[False,True]).drop_duplicates('site')
    matched=blocks.reset_index().merge(chosen[['site','POC']]).set_index(key[:-1]).sort_index()
    saved=pd.read_csv(panel+'.csv.gz').rename(columns={'poc':'POC'})
    saved=saved[saved.year==year].drop(columns='year').set_index(key[:-1]).sort_index()
    assert matched.index.equals(saved.index)
    assert (matched.values==saved.values).all()
    hourly_min=hourly.groupby(key)['Observation Count'].min()
    obs=hourly_min.reindex(matched.stack().index)
    print(year,len(chosen),len(matched),len(obs),obs.isna().sum(),(obs<18).sum(),obs.min(),flush=True)
    if (obs<18).any():print(obs[obs<18].to_string())
    eligible=hourly_min[hourly_min>=18].index
    full=w.set_index(key)
    full=full.loc[full.index.isin(eligible),'Arithmetic Mean'].unstack().dropna()
    n=full.groupby(level=['site','POC']).size().reset_index(name='n')
    select=n[n.n>=4].sort_values(['n','POC'],ascending=[False,True]).drop_duplicates('site')
    selected=full.reset_index().merge(select[['site','POC']]).set_index(key[:-1]).sort_index()
    delta=expect=0
    for (s,p),series in selected.groupby(level=['site','POC']):
        a=series.to_numpy()
        start=pd.Timestamp(year,1,1).weekday()
        effect=var=0
        for j in range(7):
            weight=(.2 if (start+j)%7<5 else -.5)
            data=a[:,j::7]
            first=([3,4,5,0][year-2021]-j)%6
            effect+=weight*(data[:,(first+3)%6]-data[:,first]).mean()/2
            var+=weight**2*data.var(axis=1,ddof=1).sum()/(2*len(data)**2)
        delta+=effect**2
        expect+=var
    print('screened',year,len(select),len(selected),delta,expect,delta/expect,flush=True)
    if year==2021:total=baseline=0
    total+=delta
    baseline+=expect
    if year==2023:print('screened development ratio',total/baseline)

