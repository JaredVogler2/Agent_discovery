"""Normal-hour sensitivity to sharing one residual per unit."""
from prepare import read,write,Counter,defaultdict,hour,hourly
import math
from scipy.optimize import linprog

def aggregate():
    models={(r['plant'],r['epa'],r['unit']):r for r in read('model')}
    normal=defaultdict(Counter)
    hist=defaultdict(set)
    for p,e,u,t,h,g,q in hourly():
        k=(p,e,u)
        if k not in models or float(h or 0)!=1:continue
        seen=hist[k]
        i=hour(t)
        seen.add(i)
        if i-1 in seen and i-2 in seen and float(q or 0)>0 and float(g or 0)>0:
            r=normal[k,t[:6]]
            r['hours']+=1
            r['energy']+=float(g)
            r['heat']+=float(q)
    ranges=[]
    for k,model in models.items():
        b=float(model['b'])
        pre=[r for (unit,t),r in normal.items() if unit==k and t<'202201']
        assert sum(r['hours'] for r in pre)==int(model['n_normal'])
        pooled=sum(r['heat']-b*r['energy'] for r in pre)/sum(r['hours'] for r in pre)
        vals=sorted((r['heat']-b*r['energy'])/r['hours'] for r in pre if r['hours']>=50)
        n=len(vals)
        assert n
        ranges.append([*k,b,n,vals[(5*n-1)//100],vals[(95*n-1)//100],vals[0],vals[-1],pooled])
    write('intercepts','plant epa unit b months lower upper minimum maximum pooled',ranges)
    write('normal','plant epa unit ym hours energy heat',[[*k,t,r['hours'],r['energy'],r['heat']]
                                    for (k,t),r in sorted(normal.items())])

def save(name,rows):
    write(name,' '.join(rows[0]),[list(r.values()) for r in rows])

def ledger():
    eia=defaultdict(Counter)
    for r in read('eia'):
        v=eia[r['plant'],r['year']+r['month'].zfill(2)]
        for k in ['heat','net']:v[k]+=float(r[k] or 0)
    records=[]
    for p in sorted(set(r['plant'] for r in read('model'))):
        pre=[r for (plant,t),r in eia.items() if plant==p and t<'202201' and r['heat']>0 and r['net']>0]
        base=sum(r['heat'] for r in pre)/sum(r['net'] for r in pre)
        for y in (2022,2023,2024):
            panel=[r for r in read('bounds') if r['plant']==p and r['ym'].startswith(str(y)) and (p,r['ym']) in eia]
            if len(panel)!=12:print('ledger omission',p,y,len(panel));continue
            heat=sum(float(r['heat']) for r in panel)
            gaps=[float(r['heat'])-float(r['eia_heat']) for r in panel]
            signed=sum(gaps)/heat
            magnitude=sum(map(abs,gaps))/heat
            pairs=Counter((int(r['crude']),int(float(r['net_rate'])>base*1.05*(1+1e-8)))
                          for r in panel if r['screen']=='qualified')
            records.append(dict(plant=p,year=y,eia_base=base,cems=heat,signed=signed,absolute=abs(signed),
                              monthly=magnitude,surviving=abs(signed)/magnitude if magnitude else '',
                              both=pairs[1,1],gross_only=pairs[1,0],net_only=pairs[0,1],neither=pairs[0,0]))
    save('ledger',records)

def fit(p,years,method,box,rows):
    A=[]
    b=[]
    for h,x,n,err in rows:
        A.extend([[u/h for u in n]+[-1],[-u/h for u in n]+[-1]])
        b.extend([1-x/h,x/h-1])
    res=linprog([0]*len(box)+[1],A_ub=A,b_ub=b,bounds=box+[(0,None)],
                options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    assert res.success,res.message
    z=res.x[:-1]
    assert all(a-1e-7<=v<=b+1e-7 for (a,b),v in zip(box,z))
    peak=max(abs(x+sum(u*v for u,v in zip(n,z))-h)/h for h,x,n,err in rows)
    assert abs(peak-res.fun)<1e-8
    local=max(e for h,x,n,e in rows)
    assert peak+1e-8>=local
    return dict(plant=p,period=years,method=method,n=len(rows),worst_local=local,tau=res.fun,
                fit0=int(res.fun<=1e-8),fit2=int(res.fun<=.02+1e-8),fit5=int(res.fun<=.05+1e-8),
                witness=' '.join(map(str,z)))

def evaluate():
    data=read('intercepts')
    n={(r['plant'],r['unit'],r['ym']):Counter({k:float(r[k]) for k in ('hours','energy','heat')}) for r in read('normal')}
    reports=[]
    fits=[]
    for p in sorted(set(r['plant'] for r in data)):
        units=[r for r in data if r['plant']==p]
        assert len(units)==len(set(r['unit'] for r in units))
        for method,lo,hi in [('central','lower','upper'),('range','minimum','maximum'),('pooled','pooled','pooled')]:
            box=[(float(r[lo]),float(r[hi])) for r in units]
            panel={}
            for r in read('bounds'):
                if r['screen']!='qualified' or r['plant']!=p:continue
                t=r['ym']
                rows=[n.get((p,u['unit'],t),Counter()) for u in units]
                hours=[v['hours'] for v in rows]
                H=sum(v['heat'] for v in rows)
                G=sum(v['energy'] for v in rows)
                if not H:print('omitted',p,t);continue
                x=sum(v['energy']*float(u['b']) for v,u in zip(rows,units))
                L,U=[x+sum(v*w for v,w in zip(hours,edge)) for edge in zip(*box)]
                f=max(0,min(1,(H-L)/(U-L))) if U>L else 0
                error=abs(L+f*(U-L)-H)/H
                assert abs(error-max(0,H-U,L-H)/H)<1e-9
                reports.append(dict(plant=p,ym=t,method=method,crude=int(r['crude']),heat=H,energy=G,
                            heat_share=H/float(r['heat']),energy_share=G/float(r['gross']),lower=L,upper=U,
                            mix=f,error=error,fit0=int(error<=1e-8),fit2=int(error<=.02+1e-8),fit5=int(error<=.05+1e-8)))
                panel[t]=(H,x,hours,error)
            for year in ('all','2022','2023','2024'):
                rows=[v for t,v in panel.items() if year=='all' or t.startswith(year)]
                if rows:fits.append(fit(p,year,method,box,rows))
    save('witnesses',reports)
    save('constant',fits)
    for method in ('central','range','pooled'):
        for alarm in (0,1):
            a=[r for r in reports if r['method']==method and r['crude']==alarm]
            print(method,'alarm',alarm,'n',len(a),'fit0/2/5',*[sum(r[k] for r in a) for k in ('fit0','fit2','fit5')])
        print('all local, no constant at 2%', [r['plant'] for r in fits if r['period']=='all' and r['method']==method
                                                  and r['worst_local']<=.02+1e-8 and not r['fit2']])

if __name__=='__main__':
    aggregate()
    ledger()
    evaluate()
