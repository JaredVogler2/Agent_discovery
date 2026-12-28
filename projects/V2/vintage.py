"""Check 2023 ERS archive revisions while preserving original outputs."""
import csv,io
from fetch import get,save
import evaluate as e
import precision as p
from validate import F,keys,load,names,read

def download():
    src=read('forecast_sources')[0]
    assert src['regime']=='0'
    sha,data=get(src['url'])
    assert sha==src['sha256']
    rows=[]
    for cat,m,y,t,key,v in list(csv.reader(io.StringIO(data)))[1:]:
        if y==t=='2023' and cat in names and int(m) in (1,6) and 'prediction interval' in key:
            rows.append([y,m,cat,key,v])
    assert len(rows)==18
    save('earlier','year issue item statistic percentage',sorted(rows))

def compare():
    e.prices,e.dates,e.forecasts=load()
    p.prices,p.dates,p.forecasts=e.prices,e.dates,e.forecasts
    def old():
        return [(e.score(y,m,k,l),p.obs(y,m,k,l,F(1,2))) for y in range(2009,2023)
                for m in (6,9,11) for k in keys for l in (0,1)]
    baseline=old()
    replaced=set()
    for r in read('earlier'):
        k=(int(r['year']),int(r['issue']),names[r['item']])
        s=r['statistic'].split()[0]
        if s=='Mid':s='Midpoint'
        assert k[0]==2023 and k[1] in (1,6) and (k,s) not in replaced
        replaced.add((k,s))
        val=F(r['percentage'])
        a=e.forecasts[k]
        if a[s]!=val:print('changed',k,s,float(a[s]),'to',float(val))
        a[s]=val
    assert len(replaced)==18
    for a in e.forecasts.values():assert a['Lower']<=a['Midpoint']<=a['Upper']
    assert old()==baseline
    print('unchanged legacy cases',len(baseline))
    out=[]
    for k in keys:
        for m in (6,9,11):
            for lag in (0,1):
                a=e.summarize([e.score(y,m,k,lag) for y in (2023,2024)],'2023-2024')
                b=p.summary([p.obs(y,m,k,lag,F(1,10)) for y in (2023,2024)])
                out.append({**a,**{'rounded_'+key:v for key,v in b.items()}})
    e.export('realtime',out)
    for r in read('realtime'):
        a=next(z for z in read('summary') if all(z[j]==r[j] for j in ('period','category','m','lag')))
        b=next(z for z in read('precision_scores') if z['cat']==r['category'] and all(z[j]==r[j] for j in ('period','m','lag')))
        for name,new,orig in [('carry residual',r['carry_residual'],a['carry_residual']),('rounded gain',r['rounded_gain'],b['gain'])]:
            if new!=orig:print(r['category'],r['m'],r['lag'],name,orig,'to',new)

if __name__=='__main__':
    import sys
    if '--download' in sys.argv:download()
    compare()
