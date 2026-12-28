"""Precision stress tests for the adaptive carry benchmark."""
from validate import F,load,eligible,keys
from evaluate import avg,export

def nearest(x,step):
    return (1 if x>=0 else -1)*int(abs(x)/step+F(1,2))*step

def worst(data,step):
    # Each interval has affine predicted values and convex total absolute error.
    # Endpoints allow either adjacent bin independently for each tied year.
    phases={(a['raw']+step/2)%step for a in data}
    def error(a,phase):
        z=a['raw']-phase
        k=z//step
        value=phase+step*k
        if z%step==step/2:
            return max(abs(value-a['truth']),abs(value+step-a['truth']))
        return abs(phase+nearest(z,step)-a['truth'])
    return max(avg([error(a,phase) for a in data]) for phase in phases)

def obs(y,m,k,lag,step):
    base=avg([prices[y-1,j,k] for j in range(1,13)])
    a=[prices[y,j,k] for j in range(1,13)]
    n=m-lag-1
    raw=100*(avg(a[:n]+[a[n-1]]*(12-n))/base-1)
    truth=100*(avg(a)/base-1)
    point=nearest(raw,step)
    f=forecasts[y,m,k]
    ers=abs(f['Midpoint']-truth)
    carry=abs(point-truth)
    return dict(y=y,m=m,cat=k,lag=lag,step=step,raw=raw,truth=truth,rounded=point,
                ers=ers,carry=carry,gain=ers-carry,
                ers_hit=int(f['Lower']<=truth<=f['Upper']) if y<=2022 else '',
                carry_hit=int(carry<=(f['Upper']-f['Lower'])/2) if y<=2022 else '')

def summary(group):
    row=group[0]
    step=row['step']
    def loss(k):
        return avg([a[k] for a in group])
    base=loss('ers')
    raw=avg([abs(a['truth']-a['raw']) for a in group])
    shared=worst(group,step)
    independent=raw+step/2
    assert loss('carry')<=shared<=independent
    return dict(ers=base,raw_loss=raw,rounded_loss=loss('carry'),gain=loss('gain'),
                shared_gain=base-shared,independent_gain=base-independent,
                threshold=2*(base-raw),latent_gain=avg([max(F(0),a['ers']-F(1,4)) for a in group])-loss('carry'))

if __name__=='__main__':
    prices,dates,forecasts=load()
    rows=[]
    scores=[]
    omissions=[]
    for cat in keys:
        for m in (6,9,11):
            for lag in (0,1):
                for step in (F(1,4),F(1,2),F(1),F(1,10)):
                    years=range(2023,2025) if step==F(1,10) else range(2009,2023)
                    data=[obs(y,m,cat,lag,step) for y in years if eligible(dates,y,m,lag)]
                    rows.extend(data)
                    splits=[data] if years.start==2023 else [data,data[:-3],data[-3:]]
                    for group in splits:
                        scores.append(dict(m=m,cat=cat,lag=lag,step=step,
                                  period=f"{group[0]['y']}-{group[-1]['y']}",n=len(group),
                                  **summary(group),
                                  wins=sum(a['gain']>0 for a in group),
                                  ties=sum(a['gain']==0 for a in group),
                                  losses=sum(a['gain']<0 for a in group),
                                  ers_hits=sum(a['ers_hit'] for a in group) if years.start<2023 else '',
                                  carry_hits=sum(a['carry_hit'] for a in group) if years.start<2023 else ''))
                    if cat=='home' and m==9 and step==F(1,2):
                        for dropped in [0,*years]:
                            omissions.append(dict(lag=lag,dropped=dropped,
                                                  **summary([a for a in data if a['y']!=dropped])))
    print('rounded carry gain at both timings and every omission',all(r['gain']>0 for r in omissions))
    for lag in (0,1):
        for k in ('gain','shared_gain','independent_gain','threshold','latent_gain'):
            a=min((r for r in omissions if r['lag']==lag),key=lambda r:r[k])
            print(lag,k,'minimum',a[k],float(a[k]),'drop',a['dropped'])
    export('rounding',rows)
    export('precision_scores',scores)
    export('precision_omissions',omissions)
