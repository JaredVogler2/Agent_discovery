"""G1a independent verification on released aggregate histograms only."""
from collections import Counter,defaultdict
from fractions import Fraction as F
import csv
from itertools import product

calendar=range(92)
weights=[30]*30+[31]*62
visits={'daily':list(calendar)}
for name,dates in zip(('early','late','weekly_early','weekly_late'),
                      ((1,8,15),(16,23,30),(1,8,15,22),(7,14,21,28))):
    visits[name]=[start+d-1 for start in (0,30,61) for d in dates]

def exact(classes):
    # Integer bisection over rational objective values using a monotone support test.
    if sum(c*min(w for _,w in opts) for c,opts in classes)==0:
        return None
    out=[]
    for op in (min,max):
        lo,hi=F(0),F(91)
        def choose(z):
            a=b=0
            for count,options in classes:
                i,j=op(options,key=lambda t:t[0]*z.denominator-t[1]*z.numerator)
                a+=count*i
                b+=count*j
            return F(a,b)
        for _ in range(96):
            z=(lo+hi)/2
            x=choose(z)
            if choose(x)==x:
                out.append(x)
                break
            if x>z:lo=z
            else:hi=z
        else:raise AssertionError
    return out

def scores(days,w):
    return sum(x*w[x] for x in days),sum(w[x] for x in days)

def endpoints(days):
    return (days[0],days[-1]) if days else (-1,-1)

def fit(records,sched):
    dates=visits[sched]
    w=weights if sched!='daily' else [1]*92
    classes=[]
    mid=Counter()
    num=den=0
    for (a,b,c,d),k in records.items():
        opts={scores([x for x in dates if l<=x<=r],w)
              for l in range(a,b+1) for r in range(c,d+1)}
        classes.append((k,opts))
        seen=[x for x in dates if (a+b)//2<=x<=(c+d)//2]
        mid[endpoints(seen)]+=k
        n,t=scores(seen,w)
        num+=n*k
        den+=t*k
    return F(num,den) if den else None,exact(classes),mid

def loose(mask,dates):
    counts=Counter()
    for (a,b),n in mask.items():
        for j in dates:
            if a<=j<=b:counts[j]+=n
    obs=(sum(j*v for j,v in counts.items()),sum(counts.values()))
    if not obs[1]:return None
    return exact([(1,[obs])]+[(sum(mask.values()),[(j,1),(0,0)]) for j in calendar if j not in dates])

annual=defaultdict(Counter)
masked=defaultdict(Counter)
for row in list(csv.reader(open('date_counts.csv')))[1:]:
    y,a,b,c,d,n=map(int,row)
    assert 0<=a<=b<=c<=d<92
    annual[y][a,b,c,d]+=n
for y,s,a,b,n in list(csv.reader(open('masked.csv')))[1:]:
    masked[int(y),s][int(a),int(b)]+=int(n)
for row in list(csv.reader(open('selection.csv')))[1:]:
    y,n,*excluded,k=map(int,row)
    assert n-sum(excluded)==k==sum(annual[y].values()) and k>=50

ranges={}
for s,dates in visits.items():
    possible=defaultdict(set)
    for l in calendar:
        for r in range(l,92):
            possible[endpoints([x for x in dates if l<=x<=r])].add(((l+r)*(r-l+1)//2,r-l+1))
    for y,rec in annual.items():
        m,src,seen=fit(rec,s)
        if s!='daily':
            assert seen==masked[y,s]
        tight=exact([(k,possible[key]) for key,k in seen.items()])
        weak=loose(seen,dates)
        if s=='daily':
            assert tight==[m,m]
        assert weak[0]<=tight[0]<=fit(rec,'daily')[0]<=tight[1]<=weak[1]
        ranges[y,s]=m,src,tight,weak

def diff(y,a,b,i):
    u=ranges[y,a][i]
    v=ranges[y+1,b][i]
    if u is None or v is None:return None
    if i==0:return v-u
    return v[0]-u[1],v[1]-u[0]

def sign(z):
    return 1 if z[0]>0 else -1 if z[1]<0 else 0

for pre in ('','weekly_'):
    for same in (False,True):
        counts=Counter()
        for y in sorted(annual):
            if y+1 not in annual:continue
            for a,b in product((pre+'early',pre+'late'),repeat=2):
                if (a==b)!=same:continue
                ref=diff(y,'daily','daily',0)
                cal=diff(y,'daily','daily',1)
                m,src,tight,weak=[diff(y,a,b,i) for i in range(4)]
                counts['total']+=1
                if m is None:continue
                counts['defined']+=1
                counts['tie']+=not m or not ref
                counts['reverse']+=m*ref<0
                if m*ref<0:print("flip",y,a,b,float(ref),float(m),[float(v) for v in tight])
                counts['large']+=m*ref<0 and min(abs(m),abs(ref))>1
                counts['exact eligible']+=src is not None
                if src and sign(src)*sign(cal)<0:
                    counts['robust']+=1
                    print('robust',y,a,b,float(ref),float(m),[float(v) for v in cal+src])
                counts['tighter']+=tight[1]-tight[0]<weak[1]-weak[0]
                counts['identified']+=bool(sign(tight))
        print(pre,same,counts)
