"""Calibrate on one P18 occupation before applying to the later section."""
from bounds import changes, longest, curve, get
from decimal import Decimal
from itertools import pairwise
import sys,csv
from statistics import mean

settings = {'main':(50,60),'fine':(25,60),'strict':(50,20)}
def load(year):
    with open(f'raw{year}.csv') as f:
        for row in csv.DictReader(f):
            x = tuple(map(Decimal,row.pop('oxygen').split()))
            assert len(x)==451
            yield row,x

def features(x,d=50,t=60,stress='main'):
    ix = tuple(range(0,len(x),d))
    offset = {'plus':2,'minus':-2}.get(stress,0)
    sparse = [x[i+int(stress=='shift' and 0<i<len(x)-1)]+offset-t for i in ix]
    grid = [v<t for v in x]
    b = tuple(v<0 for v in sparse)
    y = longest(grid)
    lin = longest([(d-j)*a+j*z<0 for a,z in pairwise(sparse) for j in range(d)]+[b[-1]])
    c = curve(ix,b)
    result = dict(low=int(any(b)),y=y,lin=lin,err=lin-y)
    if stress=='main':
        e = changes(grid)-changes(b)
        s = next(k for k,(l,u) in enumerate(c) if l<=y<=u)
        assert e%2==0 and 0<=s<=e//2
        result.update(K=e//2,S=s,abs=abs(y-lin))
    assert c[-1][0]<=lin<=c[-1][1]
    return result,c

def quant(a):
    r = (9*(len(a)+1)+9)//10
    return sorted(a)[r-1] if r<=len(a) else 1000

def save(name,rows):
    with open(name+'.csv','w') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def calibrate():
    rows,cut = [],[]
    for setting,(d,t) in settings.items():
        for meta,x in load(2007):
            res,_ = features(x,d,t)
            rows.append(dict(setting=setting,**meta,**res))
        for low in (0,1):
            g = [r for r in rows if r['setting']==setting and r['low']==low]
            cut.append(dict(setting=setting,low=low,n=len(g),**{k:quant([r[k] for r in g]) for k in ('K','S','abs')}))
    save('calibration',rows)
    save('cut',cut)

def test():
    with open('cut.csv') as f:
        cut = {(r['setting'],int(r['low'])):{k:int(r[k]) for k in ('K','S','abs')} for r in csv.DictReader(f)}
    rows = []
    for meta,x in load(2016):
        orig = int(any(a<60 for a in x[::50]))
        for setting in [*settings,'plus','minus','shift']:
            base = setting if setting in settings else 'main'
            z,c = features(x,*settings[base],stress='main' if setting in settings else setting)
            q = cut[base,z['low']]
            a,b = c[-1]
            res = dict(setting=setting,**meta,orig=orig,**z)
            for key,(l,u) in dict(K=get(c,q['K']),S=get(c,q['S']),zero=c[0],free=c[-1],
                                  lin=(max(a,z['lin']-q['abs']),min(b,z['lin']+q['abs']))).items():
                res[key+'lo'],res[key+'hi'] = l,u
                res[key+'hit'] = int(l<=z['y']<=u)
                res[key+'width'] = 2*(u-l)
            rows.append(res)
    save('evaluation',rows)
    agg = []
    def summarize(label,g):
        r = dict(group=label,n=len(g),changed=sum(x['low']!=x['orig'] for x in g))
        for k in ('K','S','zero','free','lin'):
            r[k+'hit'] = sum(x[k+'hit'] for x in g)
            r[k+'width'] = round(mean(x[k+'width'] for x in g),3)
        r['bias'] = round(mean(2*x['err'] for x in g),3)
        r['mae'] = round(mean(2*abs(x['err']) for x in g),3)
        agg.append(r)
    for setting in [*settings,'plus','minus','shift']:
        for low in (1,0):
            g = [r for r in rows if r['setting']==setting and r['low' if setting in settings else 'orig']==low]
            summarize(setting+str(low),g)
            if setting=='main' and low:
                g.sort(key=lambda r:float(r['lat']))
                for i in range(5):
                    summarize(f'omitted{i+1}',g[:i*len(g)//5]+g[(i+1)*len(g)//5:])
    save('summary',agg)

if __name__=='__main__':
    {'calibrate':calibrate,'test':test}[sys.argv[1]]()
