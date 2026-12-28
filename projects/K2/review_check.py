"""Independent K2 check by increasing/decreasing endpoints and integer bisection."""
from collections import defaultdict,Counter
from itertools import combinations_with_replacement
import csv
from pathlib import Path


def limits(signature,a,z,p,d,mode):
    low,mid,high,observed = signature
    # Unknown k splits the middle mass across the target.
    if mode=='bracket':
        return low,low+mid
    if mode=='aggregate':
        bottom,top = a,z
    else:
        bottom,top = p-d,p+d-1

    def span(k):
        groups = [(k,bottom,p-1),(mid-k,p,top)]
        if mode=='global':
            groups += [(low,a,bottom-1),(high,top+1,z)]
        return sum(n*v for n,v,w in groups),sum(n*w for n,v,w in groups)

    def first_true(predicate):
        left,right = -1,mid+1
        while left+1<right:
            center = (left+right)//2
            if predicate(center):
                right=center
            else:
                left=center
        return right

    lo = first_true(lambda k:span(k)[0]<=observed)
    hi = first_true(lambda k:span(k)[1]<observed)-1
    assert 0<=lo<=hi<=mid
    return low+lo,low+hi


def signatures(hist,p,d):
    total = sum(hist.values())
    global_sum = sum(x*n for x,n in hist.items())
    bottom = sum(n for x,n in hist.items() if x<p-d)
    band = sum(n for x,n in hist.items() if p-d<=x<p+d)
    top = total-bottom-band
    local_sum = sum(x*n for x,n in hist.items() if p-d<=x<p+d)
    return {'aggregate':(0,total,0,global_sum),'bracket':(bottom,band,top,None),
            'global':(bottom,band,top,global_sum),'local':(bottom,band,top,local_sum)}


def small():
    groups = defaultdict(set)
    for n in range(8):
        for values in combinations_with_replacement(range(1,11),n):
            for d in (1,2,3):
                for mode,s in signatures(Counter(values),6,d).items():
                    groups[d,mode,s].add(sum(v<6 for v in values))
    for (d,mode,s),actual in groups.items():
        lo,hi = limits(s,1,10,6,d,mode)
        assert actual==set(range(lo,hi+1))
    print('Small groups including repeated aggregate by delta',len(groups))


def run():
    observations = defaultdict(dict)
    with Path(__file__).with_name('histograms.csv').open() as f:
        for row in csv.DictReader(f):
            key = row['hemisphere'],int(row['year']),int(row['month'])
            x = int(row['percent'])
            assert x not in observations[key]
            observations[key][x] = int(row['km2']),int(row['cells'])
    assert len(observations)==32
    assert all(set(v)==set(range(101)) for v in observations.values())
    for hemisphere in ('north','south'):
        assert len({tuple(map(sum,zip(*v.values()))) for k,v in observations.items() if k[0]==hemisphere})==1
    for col in (0,1):
        count = Counter()
        bounds = {}
        for key,data in observations.items():
            hist = {x:row[col] for x,row in data.items() if x>=15}
            actual = sum(n for x,n in hist.items() if x<80)
            for d in range(1,11):
                for mode,s in signatures(hist,80,d).items():
                    l,h = limits(s,15,100,80,d,mode)
                    assert l<=actual<=h
                    if mode=='local' and d==1:
                        assert l==actual==h
                    bounds[key,d,mode]=l,h
                if key[1] in (2007,2008):
                    g = bounds[key,d,'global']
                    local = bounds[key,d,'local']
                    count['unchanged',d] += g==bounds[key,d,'bracket']
                    count['narrow',d] += local[1]-local[0]<g[1]-g[0]
        print('Weight column',col,'unchanged and narrowed at 5',count['unchanged',5],count['narrow',5])
        for year in [2007,2008,2009]:
            agg = 0
            for d in range(1,11):
                modes = ('aggregate','bracket','global','local')
                ident = Counter()
                tied = Counter()
                for side in ('north','south'):
                    for m in (2,5,8,11):
                        for mode in modes:
                            before = bounds[(side,year-1,m),d,mode]
                            after = bounds[(side,year,m),d,mode]
                            lo,hi = after[0]-before[1],after[1]-before[0]
                            ident[mode]+=lo>0 or hi<0
                            tied[mode]+=lo==0 or hi==0
                            if mode=='aggregate' and d==1:
                                agg+=lo<0<hi
                print(year,d,*(ident[k] for k in modes),'ties',sum(tied.values()))
            print('Aggregate strict ambiguity',year,agg)


if __name__=='__main__':
    small()
    run()
