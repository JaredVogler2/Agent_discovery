import csv,datetime,collections
from fractions import Fraction as F

def read(path):
    with open(path+'.csv') as f:
        return list(csv.DictReader(f))

keys=['all','home','away']
names=dict(zip(['All food','Food at home','Food away from home'],keys))
def load():
    prices,dates,forecasts={}, {}, {}
    rows=read('prices')
    assert len(rows)==204
    for idx,r in enumerate(rows):
        y,m=int(r['year']),int(r['month'])
        assert (y-2008)*12+(m-1)==idx
        assert len(r['sha256'])==64
        day=datetime.date.fromisoformat(r['released'])
        assert day.strftime('%m%d%Y') in r['url']
        dates[y,m]=day
        if r['correction_word']=='1':print('review correction wording',y,m)
        for cat in keys:
            prices[y,m,cat]=F(r[cat])
            if idx>0:
                back=rows[idx-1]
                if F(back[cat])!=F(r['prev_'+cat]):print('revision or error',y,m,cat,r['prev_'+cat],back[cat])
    for r in read('forecasts'):
        y,m,k,v=int(r['year']),int(r['issue']),names[r['item']],F(r['percentage'])
        attr=r['statistic'].split()[0]
        a=forecasts.setdefault((y,m,k),{})
        assert attr not in a and int(r['regime'])==int(y>=2023)
        a[attr]=v
    assert len(forecasts)==16*4*3
    for key,a in forecasts.items():
        assert len(a)==(2 if key[0]<2023 else 3)
        a.setdefault('Midpoint',(a['Lower']+a['Upper'])/2)
        assert a['Lower']<=a['Midpoint']<=a['Upper']
    return prices,dates,forecasts

def eligible(dates,y,m,lag):
    return (max(dates[y-1,i] for i in range(1,13))<=datetime.date(y,1,22) and
            max(dates[y,i] for i in range(1,m-lag))<=datetime.date(y,m,22))

if __name__=='__main__':
    p,d,e=load()
    print('release rows',len(d),'price cells',len(p),'forecast triples',len(e))
    print('exclusions',[(y,m,lag) for y in range(2009,2025) for m in (6,9,11) for lag in (0,1) if not eligible(d,y,m,lag)])
