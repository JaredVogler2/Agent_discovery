"""Independent reviewer check from EIA subset. Run python3 -B review_check.py."""
import csv,gzip,math
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
import numpy as np

data=defaultdict(dict)
with gzip.open(Path(__file__).with_name('raw.csv.gz'),'rt') as f:
    for w,t,a,b,u in list(csv.reader(f))[1:]:
        g=data[w,a,b]
        i=int(t)
        try:x=float(u.replace(',',''))
        except ValueError:x=None
        g[i]=x if i not in g and x is not None and math.isfinite(x) else None
windows=sorted(set(w for w,a,b in data))
parts=defaultdict(dict)
for (w,a,b),d in data.items():
    if a>=b:continue
    x=tuple(d.get(i) for i in range(-2,170))
    y=tuple(data.get((w,b,a),{}).get(i) for i in range(-2,170))
    if None not in x+y:parts[w][a,b]=(x,y)


def ranks(a):
    c=Counter(a)
    if len(c)<8:return
    m={}
    i=-len(a)
    for t in sorted(c):
        m[t]=i+c[t]
        i+=2*c[t]
    return np.array([m[t] for t in a])


@lru_cache(None)
def pick(w,e,sa=0,sb=0,mode='clean'):
    if e not in parts[w]:return None,-2
    x,y=parts[w][e]
    if mode=='coarse':
        def rounded(t):
            return math.copysign(math.floor(abs(t)/100+0.5),t)
        x,y=tuple(map(rounded,x)),tuple(map(rounded,y))
    if mode=='transform':
        x,y=[tuple(100*t+abs(t)+17 for t in v) for v in [x,y]]
    a=ranks(x[2-sa:170-sa])
    if a is None:return None,-2
    scores=[]
    for lag in [-1,0,1]:
        b=ranks(y[2-sb-lag:170-sb-lag])
        if b is None:return None,-2
        scores.append(-(a@b)/math.sqrt((a@a)*(b@b)))
    hi,second,_=sorted(scores,reverse=True)
    return (scores.index(hi)-1 if hi-second>1e-12 else None),scores[1]

good=set.intersection(*[{e for e in parts[w] if pick(w,e)[0]==0 and pick(w,e)[1]>=.8} for w in windows[:2]])
print('training',len(good))
while True:
    deg=Counter(x for e in good for x in e)
    kept={e for e in good if min(deg[x] for x in e)>=3}
    if kept==good:break
    good=kept
components=[]
todo=set(deg)
while todo:
    c={todo.pop()}
    while True:
        new=c|{x for e in good if c.intersection(e) for x in e}
        if c==new:break
        c=new
    todo-=c
    components.append(sorted(c))
nodes=min(components,key=lambda x:(-len(x),x))
edges=sorted(e for e in good if e[0] in nodes)
print('retained',len(nodes),len(edges),nodes)
cases=[(None,0)]+[(x,s) for x in nodes for s in [-1,1]]
H=np.array([[s*((a==x)-(b==x)) for a,b in edges] for x,s in cases])
print('distance',min(np.sum(v!=u) for i,v in enumerate(H) for u in H[:i]))


def assess(w,t,mode):
    x,s=cases[t]
    y=[]
    for e in edges:
        args=(w,e,s*(e[0]==x),s*(e[1]==x))
        vote=pick(*args,mode)[0]
        if mode=='clean':assert vote==pick(*args,'transform')[0]
        y.append(2 if vote is None else vote)
    keep=np.array(y)!=2
    h=H[:,keep]
    raw=np.array(y)[keep]
    m=len(raw)
    pert=np.tile(raw,(2*m+1,1))
    for i in range(m):
        pert[2*i+1:2*i+3,i]=sorted({-1,0,1}-{raw[i]})
    # Hamming matches as sum of three indicator matrix products
    scores=sum((pert==k).astype(int)@(h==k).T for k in [-1,0,1])
    margin=scores[:,t]-np.delete(scores,t,axis=1).max(axis=1)
    assert (margin.min()>0)==(margin[0]>=3)
    nonzero=sum((pert==k).astype(int)@(h==k).T for k in [-1,1])
    denom=np.sum(h!=0,axis=1)
    denom[denom==0]=1
    vote=nonzero/denom
    vote[:,0]=.5
    if t==0:local=(vote[:,1:]<=.5).all(axis=1)
    else:local=vote[:,t]>np.delete(vote,t,axis=1).max(axis=1)
    e=h[t]!=0
    return np.array([margin[0]>0,margin.min()>0,local[0],local.all(),
                     np.sum(h[t,e]==raw[e]),e.sum(),np.sum(H[t]!=0)-e.sum()],int)


for mode in ['clean','coarse']:
    overall=[]
    for w in windows[2:]:
        z=np.array([assess(w,t,mode) for t in range(len(cases))])
        print(mode,w,'null',z[0,:4],'slip',z[1:].sum(axis=0))
        overall.append(z[1:].sum(axis=0))
    allweeks=sum(overall)
    print('all',allweeks,'leave-one-out joint/local robust', (allweeks-overall)[:,[1,3]])

# Exhaust all small graphs and observations, computing the shortest Hamming
# distance to the complement of each candidate's strict winning region.
from itertools import combinations,product
checked=0
for n in range(2,5):
    universe=list(combinations(range(n),2))
    for mask in product([0,1],repeat=len(universe)):
        ed=[e for e,bit in zip(universe,mask) if bit]
        p=np.array([[s*((a==x)-(b==x)) for a,b in ed] for x,s in [(None,0)]+list(product(range(n),[-1,1]))])
        obs=np.array(list(product([-1,0,1],repeat=len(ed))))
        loss=np.sum(obs[:,None,:]!=p,axis=2)
        dist=np.sum(obs[:,None,:]!=obs,axis=2)
        for t in range(len(p)):
            g=np.delete(loss,t,axis=1).min(axis=1)-loss[:,t]
            nearest=dist[:,g<=0].min(axis=1)
            assert np.all(nearest==np.maximum(0,(g+1)//2))
            checked+=len(g)
print('small profiles',checked)
