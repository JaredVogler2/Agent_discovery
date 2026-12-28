"""Exact attainable longest lengths under a bound on hidden crossing pairs."""
from functools import cache
from itertools import pairwise,product
from collections import Counter
from bounds import longest,changes,curve,get
from study import quant,load,settings,save,features

@cache
def feasible(ix,b,k):
    out = set() if any(b) else {0}
    n = len(ix)
    def interval(left,right,cost,lo,hi):
        if cost>k or hi<lo:
            return
        def outside(i,j):
            return curve(tuple(x-ix[i] for x in ix[i:j]),b[i:j]) if i<j else [(0,0)]
        a,z = outside(0,left),outside(right,n)
        rem = k-cost
        other = min(max(get(a,t)[0],get(z,rem-t)[0]) for t in range(rem+1))
        out.update(range(max(lo,other),hi+1))
    # anchors containing observed low cells i..j
    for i in range(n):
        for j in range(i,n):
            if not b[j]:
                break
            l = i>0 and b[i-1]
            r = j+1<n and b[j+1]
            u = ix[i-1]+1+l if i else ix[i]
            v = ix[j+1]-1-r if j+1<n else ix[j]
            if u<=ix[i] and ix[j]<=v:
                interval(i,j+1,l+r,ix[j]-ix[i]+1,v-u+1)
    # anchors containing no observations
    for i in range(1,n):
        interval(i,i,1+b[i-1]*b[i],1,ix[i]-ix[i-1]-1-b[i-1]-b[i])
    assert (min(out),max(out))==get(curve(ix,b),k)
    return frozenset(out)

def exhaustive():
    counts = Counter()
    for n in range(2,10):
        for keep in product(range(2),repeat=n-2):
            ix = (0,)+tuple(i+1 for i,v in enumerate(keep) if v)+(n-1,)
            uniform = len({j-i for i,j in pairwise(ix)})==1
            truth = {}
            for z in product(range(2),repeat=n):
                b = tuple(z[x] for x in ix)
                truth.setdefault(b,[]).append(((changes(z)-changes(b))//2,longest(z)))
            for b,vals in truth.items():
                for k in range(n+1):
                    actual = {y for t,y in vals if t<=k}
                    assert feasible(ix,b,k)==actual,(ix,b,k,actual)
                    hole = max(actual)-min(actual)+1>len(actual)
                    assert not hole or k>0
                    key = ('uniform' if uniform else 'irregular','holes' if hole else 'full')
                    if hole and not counts[key]:
                        print('first example',key,ix,b,k,sorted(actual))
                    counts[key]+=1
        feasible.cache_clear()
    print(sorted(counts.items()))

def observed():
    rows,summary = [],[]
    for setting,(d,t) in settings.items():
        ix = tuple(range(0,451,d))
        cuts = {}
        for year in (2007,2016):
            g = []
            for meta,x in load(year):
                z,c = features(x,d,t)
                b = tuple(x[i]<t for i in ix)
                e = next(k for k in range(z['S'],z['K']+1) if z['y'] in feasible(ix,b,k))
                assert z['S']<=e<=z['K']
                g.append((dict(year=year,setting=setting,station=meta['station'],E=e,**z),b))
            for low in (1,0):
                sub = [(r,b) for r,b in g if r['low']==low]
                for kind in ('K','S','E'):
                    if year==2007:
                        cuts[low,kind] = quant([r[kind] for r,b in sub])
                    k = cuts[low,kind]
                    for r,b in sub:
                        a = feasible(ix,b,k)
                        r[kind+'size'] = len(a)
                        r[kind+'hull'] = max(a)-min(a)+1
                        r[kind+'cover'] = int(r['y'] in a)
                        r[kind+'interval'] = int(min(a)<=r['y']<=max(a))
                    stat = dict(year=year,setting=setting,low=low,n=len(sub),score=kind,cut=k)
                    for what in ('size','hull','cover','interval'):
                        stat[what] = sum(r[kind+what] for r,b in sub)
                    stat['holes'] = sum(r[kind+'size']<r[kind+'hull'] for r,b in sub)
                    stat['EgtS'] = sum(r['E']>r['S'] for r,b in sub)
                    summary.append(stat)
            rows.extend(r for r,b in g)
    save('lengths',rows)
    save('sizes',summary)

if __name__=='__main__':
    exhaustive()
    observed()
