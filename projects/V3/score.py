"""Heat upper bounds from continuously divisible monthly output."""
from prepare import read,write,Counter,defaultdict
from calendar import monthrange
import math

def bound(rows,G,clock,slack=.01,penalty=.5,residual='a',mode='dispatch'):
    budgets=[]
    total=0
    for u,r in rows:
        a,b,c=u[residual],u['b'],u['C']
        hours=clock if mode in ('calendar','totals') else r['hours']
        extra=clock if mode=='totals' else r['exceptional']
        total+=a*hours+penalty*(a+b*c)*extra
        cap=c*hours
        if mode=='actual':
            if r['energy']>cap*(1+1e-8):return None
            total+=b*min(cap,r['energy']*(1+slack))
        else:budgets.append((b,cap))
    if mode=='actual':return total
    capacity=sum(c for _,c in budgets)
    if G>capacity*(1+1e-8):return None
    left=min(capacity,G*(1+slack))
    for b,cap in sorted(budgets,reverse=True):
        amount=min(left,cap)
        left-=amount
        total+=b*amount
    assert abs(left)<1e-6
    return total

def number(r):
    return {k:float(v) for k,v in r.items() if k not in ('plant','epa','unit','ym')}

def cases():
    model={}
    ref=defaultdict(Counter)
    unit=defaultdict(list)
    for r in read('model'):
        model[r['plant'],r['epa'],r['unit']]=number(r)
        ref[r['plant']].update(number(r))
    for r in read('test'):
        u=model[r['plant'],r['epa'],r['unit']]
        unit[r['plant'],r['ym']].append((u,number(r)))
    eia=defaultdict(Counter)
    for r in read('eia'):
        v=eia[r['plant'],r['year']+r['month'].zfill(2)]
        for k in ('net','heat','electric_heat'):
            v[k]+=float(r[k] or 0)
    for (p,t),rows in sorted(unit.items()):
        totals=Counter()
        for _,r in rows:totals.update(r)
        yield p,t,rows,totals,eia[p,t],ref[p]['heat']/ref[p]['energy']

def assess(p,t,rows,s,q,ref):
    H,G,U,R=s['heat'],s['energy'],s['hours'],s['raw']
    Q,N,L=q['heat'],q['net'],q['electric_heat']
    clock=24*monthrange(int(t[:4]),int(t[4:]))[1]
    gross=lambda v,d:v/d if d>0 else ''
    row=dict(plant=p,ym=t,hours=U,gross=G,raw=R,heat=H,net=N,eia_heat=Q,electric_heat=L,
             exceptions=s['exceptional'],null_load=s['null_load'],zero_time_heat=s['zero_time_heat'],
             missing_time=s['missing_time'],base=ref,gross_rate=gross(H,G),net_rate=gross(Q,N),
             electric_rate=gross(L,N),net_gross=gross(N,G),fuel_ratio=gross(Q,H))
    issues=[]
    if s['invalid']:issues.append('invalid')
    if G<=0 or H<=0:issues.append('no_output')
    if U<200:issues.append('short')
    if N<=0:issues.append('no_net')
    if G and not .80<=N/G<=1.02:issues.append('net_gross')
    if H and not .95<=Q/H<=1.05:issues.append('fuel')
    if bound(rows,G,clock) is None:issues.append('capacity')
    row['screen']=' '.join(issues) if issues else 'qualified'
    row['crude']=int(H>G*ref*1.05*(1+1e-8)) if G>0 else ''
    for name,params in [('primary',{}),('calendar',dict(mode='calendar')),('totals',dict(mode='totals')),
                        ('actual',dict(mode='actual')),('no_slack',dict(slack=0)),
                        ('no_start',dict(penalty=0)),('double',dict(penalty=1)),
                        ('maximum',dict(residual='a_max')),('fuel5',{}),('raw_mw',{})]:
        d=bound(rows,R if name=='raw_mw' else G,clock,**params)
        f=1 if name=='no_slack' else (.95 if name=='fuel5' else .98)
        row[name]=(f*H/d-1) if d else ''
    return row

if __name__=='__main__':
    panel=[assess(*c) for c in cases()]
    write('bounds',' '.join(panel[0]),[list(r.values()) for r in panel])
    eligible=[r for r in panel if r['screen']=='qualified']
    print('screens',Counter(r['screen'] for r in panel))
    print('coverage',Counter(r['plant'] for r in eligible))
    print('meets minimum',len(eligible)>=36 and len({r['plant'] for r in eligible})>=2)
    print('crude alarms',sum(r['crude'] for r in eligible))
    for k in list(panel[0])[list(panel[0]).index('primary'):]:
        scored=[r for r in eligible if r[k]!='']
        flags={(r['plant'],int(r['ym'][:4])*12+int(r['ym'][4:])) for r in scored if r[k]>1e-8}
        pairs=sorted((p,m) for p,m in flags if (p,m-1) in flags)
        print(k,'supported',len(scored),'crossings',len(flags),'adjacent pairs',len(pairs),
              'max margin',max((r[k] for r in scored),default=None))
