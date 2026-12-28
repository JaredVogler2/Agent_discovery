"""All losses are in percentage points of previous year's index."""
from validate import F,keys,eligible,load
from fetch import save

def avg(x):
    return sum(x,F(0))/len(x)

def score(y,m,cat,lag):
    p=[prices[y-1,j,cat] for j in range(1,13)]
    a=[prices[y,j,cat] for j in range(1,13)]
    base=avg(p)
    last=m-1-lag
    r=12-last
    observed=sum(a[:last])
    actual=avg(a[last:])
    annual=100*(avg(a)/base-1)
    initial=forecasts[y,1,cat]
    issue=forecasts[y,m,cat]
    def target(f):
        return base*(1+f/100)
    def paths(f):
        t=target(f)
        paths=[[t]*12,[x*t/base for x in p],[p[-1]+F(2*j,13)*(t-p[-1]) for j in range(1,13)]]
        assert all(avg(x)==t for x in paths)
        return [avg(x[last:]) for x in paths]
    def unfill(f):
        return (12*target(f)-observed)/r
    def loss(z):
        val=100*abs(z-actual)/base
        updated=100*((observed+r*z)/(12*base)-1)
        assert val*r/12==abs(updated-annual)
        return val
    def oracle(values):
        return loss(max(min(values),min(max(values),actual)))
    frozen=paths(initial['Midpoint'])
    expanded=paths(initial['Lower'])+paths(initial['Upper'])
    endpoints=[unfill(issue[k]) for k in ['Lower','Upper']]
    current=loss(unfill(issue['Midpoint']))
    assert current*r/12==abs(issue['Midpoint']-annual)
    best=oracle(frozen)
    assert oracle(expanded)<=best<=min(map(loss,frozen))
    return dict(y=y,m=m,category=cat,lag=lag,r=r,base=base,realized=annual,
                jan=initial['Midpoint'],later=issue['Midpoint'],
                unobserved=actual,implied=unfill(issue['Midpoint']),
                jan_mae=abs(initial['Midpoint']-annual),later_mae=current*r/12,
                remaining=current,flat=loss(frozen[0]),proportional=loss(frozen[1]),
                ramp=loss(frozen[2]),carry=loss(a[last-1]),oracle=best,
                expanded=oracle(expanded),best_later=oracle(endpoints),
                worst_later=max(map(loss,endpoints)),width=100*(max(endpoints)-min(endpoints))/base)

def export(name,rows):
    def fmt(x):
        return f'{float(x):.9f}' if isinstance(x,F) else x
    save(name,' '.join(rows[0]),[[fmt(x) for x in row.values()] for row in rows])

def summarize(data,label):
    ex=data[0]
    row=dict(period=label,category=ex['category'],m=ex['m'],lag=ex['lag'],n=len(data))
    for k in list(ex)[list(ex).index('jan_mae'):]:
        row[k]=avg([s[k] for s in data])
    row['decline']=row['jan_mae']-row['later_mae']
    for k in ('flat','proportional','ramp','carry','oracle','expanded'):
        mech=row['jan_mae']-row[k]*ex['r']/12
        row[k+'_filling']=mech
        row[k+'_residual']=row['decline']-mech
        gap=[s[k]-s['remaining'] for s in data]
        assert row[k+'_residual']==avg(gap)*ex['r']/12
        for suffix,value in zip(('win','tie','loss'),(1,0,-1)):
            row[k+'_'+suffix]=sum((int(x>0)-int(x<0))==value for x in gap)
        loo=[(sum(gap)-x)/(len(gap)-1) for x in gap]
        row[k+'_loo_min']=min(loo)
        row[k+'_loo_max']=max(loo)
    return row

if __name__=='__main__':
    prices,dates,forecasts=load()
    rows=[]
    summary=[]
    for cat in keys:
        for m in (6,9,11):
            for lag in (0,1):
                group=[score(y,m,cat,lag) for y in range(2009,2025) if eligible(dates,y,m,lag)]
                rows.extend(group)
                for lo,hi in ((2009,2022),(2009,2019),(2020,2022),(2023,2024)):
                    data=[s for s in group if lo<=s['y']<=hi]
                    a=summarize(data,f'{lo}-{hi}')
                    summary.append(a)
                    if (cat,m,lag,lo,hi)==('home',9,0,2009,2022):
                        assert len(data)>=10
                        print('annual decline',a['decline']>0)
                        print('oracle prediction',a['oracle_loo_min']>0 and a['oracle']>a['remaining'])
    export('losses',rows)
    export('summary',summary)
