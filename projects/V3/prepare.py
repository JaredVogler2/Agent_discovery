"""Prepare calibration and evaluation inputs. No held-out scores here."""
import csv,gzip,math,datetime,sys
from collections import defaultdict,Counter
from functools import lru_cache

def read(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))

def write(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

@lru_cache(maxsize=None)
def hour(stamp):
    d=datetime.datetime.strptime(stamp,'%Y%m%d%H')
    return d.toordinal()*24+d.hour

def hourly():
    with gzip.open('hourly.csv.gz','rt') as f:
        it=csv.reader(f)
        next(it)
        for p,e,u,t,h,g,q in it:
            yield p,e,u,t,h,g,q

def eligibility():
    yrs=list(range(2019,2025))
    heat=Counter()
    coal=Counter()
    links=defaultdict(set)
    active=defaultdict(set)
    for r in read('eia'):
        key=r['plant'],int(r['year'])
        amount=float(r['heat'] or 0)
        heat[key]+=amount
        if r['prime']=='ST' and r['fuel']=='coal':coal[key]+=amount
    for r in read('crosswalk'):
        if r['boiler'] or r['generator']:
            links[r['plant'],r['epa'],r['unit']].add((r['boiler'],r['generator']))
    steam={p for p,y in heat if all(heat[p,i]>0 and coal[p,i]>=.95*heat[p,i] for i in yrs)}
    for p,e,u,t,h,g,q in hourly():
        if p in steam and float(h or 0)>0:active[p,int(t[:4])].add((e,u))
    rows=[]
    linkage=[]
    keep=[]
    for p in sorted({p for p,y in heat}):
        units=set.union(*(active[p,i] for i in yrs))
        reason='eligible'
        if p not in steam:reason='annual_steam_coal'
        elif len(units)<2:reason='unit_count'
        elif any(active[p,i]!=units for i in yrs):reason='changed_units'
        elif any(not links[p,e,u] for e,u in units):reason='no_link'
        if reason=='eligible':
            keep.extend((p,e,u) for e,u in sorted(units))
        for e,u in sorted(units):
            link=links[p,e,u]
            linkage.append([p,e,u,len(link),' '.join(a+':'+b for a,b in sorted(link))])
        rows.append([p,reason,*[len(active[p,i]) if p in steam else '' for i in yrs]])
    write('panel','plant screen n2019 n2020 n2021 n2022 n2023 n2024',rows)
    write('links','plant epa unit pairs boiler_generator',linkage)
    return set(keep)

def monthlies(keep,train):
    sums=defaultdict(Counter)
    normal=defaultdict(list)
    prior=defaultdict(set)
    seen=set()
    for p,e,u,t,h,g,q in hourly():
        unit=p,e,u
        if unit not in keep:continue
        if train and int(t[:4])>2021:continue
        if not train and int(t[:4])<2021:continue
        key=unit+(t[:6],)
        a=sums[key]
        stamp=hour(t)
        if (unit,t) in seen:a['invalid']+=1
        seen.add((unit,t))
        if h=='':a['missing_time']+=1
        active=float(h or 0)
        mw=float(g or 0)
        fuel=float(q or 0)
        if active<0 or active>1 or not math.isfinite(active) or (active and not q) or min(fuel,mw)<0 or not math.isfinite(fuel+mw):
            a['invalid']+=1
            continue
        if active==1:prior[unit].add(stamp)
        if active==fuel==0:continue
        a['null_load']+=int(not g)
        a['zero_time_heat']+=int(active==0)
        a['hours']+=active
        a['energy']+=mw*active
        a['raw']+=mw
        a['heat']+=fuel
        a['mw_max']=max(a['mw_max'],mw)
        if active==1 and mw>0 and fuel>0 and {stamp-1,stamp-2}<=prior[unit]:
            if train:normal[key].append((mw,fuel))
        else:a['exceptional']+=1
    first=2019 if train else 2022
    rows=[]
    fields='hours energy raw heat exceptional mw_max invalid null_load zero_time_heat missing_time'.split()
    for p,e,u in sorted(keep):
        for y in range(first,first+3):
            for m in range(1,13):
                key=p,e,u,str(y)+f'{m:02d}'
                rows.append([*key,*[sums[key][k] for k in fields]])
    write('train' if train else 'test','plant epa unit ym '+' '.join(fields),rows)
    return sums,normal

def calibrate():
    keep=eligibility()
    sums,normal=monthlies(keep,True)
    model=[]
    excluded=[]
    for p,e,u in sorted(keep):
        valid=[k for k,v in sums.items() if k[:3]==(p,e,u) and not v['invalid'] and v['energy']>0]
        x=[pair for k in valid for pair in normal[k]]
        n=len(x)
        print(p,e,u,n)
        if n<1000:
            excluded.append(p)
            continue
        ac=math.fsum(a for a,b in x)/n
        bc=math.fsum(b for a,b in x)/n
        den=math.fsum((a-ac)**2 for a,b in x)
        slope=math.fsum((a-ac)*(b-bc) for a,b in x)/den if den else 8
        b=max(5,min(12,slope))
        res=sorted(h-b*g for g,h in x)
        a=max(0,res[(99*n-1)//100])
        peak=max(0,res[-1])
        C=1.05*max(sums[k]['mw_max'] for k in valid)
        model.append([p,e,u,n,len(valid),a,b,C,peak,sum(sums[k]['energy'] for k in valid),sum(sums[k]['heat'] for k in valid)])
    print('exclude by 1000 hour gate',sorted(set(excluded)))
    write('model','plant epa unit n_normal n_months a b C a_max energy heat',[r for r in model if r[0] not in excluded])

if __name__=='__main__':
    if sys.argv[1]=='train':calibrate()
    else:monthlies({(r['plant'],r['epa'],r['unit']) for r in read('model')},False)
