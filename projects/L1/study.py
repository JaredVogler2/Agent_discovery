"""Offline benchmark. standard Python 3.12."""
import csv
import gzip
from collections import Counter, defaultdict
from fractions import Fraction
from math import sqrt
from retrieve import HOME, WEEKS

LAGS = (-1,0,1)
INJECTIONS = [(0,0),(-1,0),(1,0),(0,-1),(0,1)]

def write(name,columns,rows):
    with (HOME/name).open('w') as fp:
        writer = csv.writer(fp,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)

def read():
    data = defaultdict(lambda: defaultdict(dict))
    with gzip.open(HOME/'raw.csv.gz','rt') as fp:
        records = csv.reader(fp)
        next(records)
        for w,h,a,b,v in records:
            if a==b:
                continue
            col = data[w][a,b]
            try:
                x = Fraction(v.replace(',',''))
                if x.denominator==1:
                    x = int(x)
            except (ValueError,ZeroDivisionError):
                x = None
            col[int(h)] = x if int(h) not in col else None
    return data

def ranks(z):
    counts = Counter(z)
    if len(counts)<8:
        return None
    values, start = {}, -len(z)
    for x,n in sorted(counts.items()):
        values[x] = start+n
        start += 2*n
    return [values[x] for x in z]

def compare(data,a,b,sa=0,sb=0,kind='raw'):
    def values(i,j):
        col = data.get((i,j),{})
        x = [col.get(t) for t in range(-2,170)]
        if None in x:
            return None
        if kind=='mapped':
            return [100*v+abs(v)+17 for v in x]
        if kind=='coarse':
            return [(1 if v>=0 else -1)*((abs(v)+50)//100) for v in x]
        return x
    u,v = values(a,b),values(b,a)
    if u is None or v is None:
        return None,'coverage',None
    r = ranks(u[2-sa:170-sa])
    scores = []
    for lag in LAGS:
        q = ranks(v[2-sb-lag:170-sb-lag])
        if not r or not q:
            return None,'variation',None
        scores.append(-sum(i*j for i,j in zip(r,q))/
                      sqrt(sum(i*i for i in r)*sum(i*i for i in q)))
    best = sorted(scores)
    if best[-1]-best[-2]<=1e-12:
        return None,'tie',scores[1]
    return LAGS[scores.index(best[-1])],'ok',scores[1]

def component(edges,k):
    adj = defaultdict(set)
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    while any(len(v)<k for v in adj.values()):
        doomed = {a for a in adj if len(adj[a])<k}
        adj = {a:v-doomed for a,v in adj.items() if a not in doomed}
    parts = []
    while adj:
        pending = {min(adj)}
        part = set()
        while pending:
            x = pending.pop()
            part.add(x)
            pending.update(adj.pop(x)-part)
        parts.append(sorted(part))
    return min(parts,key=lambda p:(-len(p),p),default=[])

def train(data):
    edges, rows = [], []
    for a,b in sorted({tuple(sorted(pair)) for w in WEEKS[:2] for pair in data[w]}):
        details = [compare(data[w],a,b) for w in WEEKS[:2]]
        good = all(h==0 and score>=.80 for h,_,score in details)
        if good:
            edges.append((a,b))
        rows.append([a,b,*details[0],*details[1],int(good)])
    nodes = component(edges,3)
    if len(nodes)<6:
        print('INCONCLUSIVE. Descriptive fallback')
        nodes = component(edges,2)
    fixed = [(a,b) for a,b in edges if a in nodes and b in nodes]
    write('training.csv','a b lag1 status1 rho1 lag2 status2 rho2 pass fixed',
          (r+[int(tuple(r[:2]) in fixed)] for r in rows))
    print('pairs, passing, nodes, fixed',len(rows),len(edges),len(nodes),len(fixed))
    print(nodes)
    assert fixed
    return nodes,fixed

def candidates(nodes):
    return [('null',0)]+[(x,s) for x in nodes for s in (-1,1)]

def vector(edges,truth):
    node,sign = truth
    return tuple(sign*((node==a)-(node==b)) for a,b in edges)

def dist(x,y):
    return sum(a!=b for a,b in zip(x,y,strict=True))

def choose(loss):
    m = min(loss)
    return loss.index(m) if loss.count(m)==1 else -1

def local(edges,word,ids):
    deg, hits = Counter(),Counter()
    for (a,b),h in zip(edges,word):
        deg.update((a,b))
        if h:
            hits[a,h]+=1
            hits[b,-h]+=1
    contenders = [(Fraction(k,deg[a]),ids[a,s]) for (a,s),k in hits.items() if 2*k>deg[a]]
    if not contenders:
        return 0
    scores = sorted(contenders,reverse=True)
    return -1 if len(scores)>1 and scores[0][0]==scores[1][0] else scores[0][1]

def trial(nodes,edges,word,truth):
    cases = candidates(nodes)
    ids = {k:i for i,k in enumerate(cases)}
    index = ids[truth]
    vectors = [vector(edges,c) for c in cases]
    losses = [dist(v,word) for v in vectors]
    gap = min(losses[:index]+losses[index+1:])-losses[index]
    joint = choose(losses)
    vote = local(edges,word,ids)
    robust,robust_v = joint==index,vote==index
    for j,old in enumerate(word):
        for new in LAGS:
            if new==old:
                continue
            loss2 = [z+(v[j]!=new)-(v[j]!=old) for z,v in zip(losses,vectors)]
            if choose(loss2)!=index:
                robust = False
            if local(edges,word[:j]+[new]+word[j+1:],ids)!=index:
                robust_v = False
    assert robust==(gap>=3)
    true = vectors[index]
    def label(i):
        return 'abstain' if i<0 else '%s%+d'%cases[i]
    return [len(word),sum(bool(h) for h in true),sum(h==g!=0 for h,g in zip(word,true)),
            losses[index],gap,label(joint),label(vote),int(joint==index),int(vote==index),
            int(robust),int(robust_v)]

def run():
    data = read()
    nodes,edges = train(data)
    labels,results = [],[]
    for w in WEEKS[2:]:
        for kind in ('raw','coarse'):
            lookup = {}
            for a,b in edges:
                for sa,sb in INJECTIONS:
                    res = compare(data[w],a,b,sa,sb,kind)
                    if kind=='raw':
                        assert res==compare(data[w],a,b,sa,sb,'mapped')
                    labels.append([w,kind,a,b,sa,sb,*res])
                    lookup[a,b,sa,sb] = res[0]
            for x,s in candidates(nodes):
                kept,word = [],[]
                for a,b in edges:
                    h = lookup[a,b,s*(a==x),s*(b==x)]
                    if h is not None:
                        kept.append((a,b))
                        word.append(h)
                incident = sum(x in e for e in edges)
                results.append([w,kind,x,s,incident,*trial(nodes,kept,word,(x,s))])
            part = results[-2*len(nodes):]
            print(w,kind,'null',results[-len(part)-1][-4:],
                  'slips',*[sum(r[i] for r in part) for i in range(-4,0)],flush=True)
    write('labels.csv','week kind a b sa sb lag status rho0',labels)
    write('trials.csv','week kind node shift incident kept visible correct loss gap joint local J L J1 L1',results)
    for kind in ('raw','coarse'):
        part = [r for r in results if r[1]==kind and r[3]]
        print(kind,len(part),'incident and accuracy counts',
              *[sum(r[i] for r in part) for i in (4,6,7,-4,-3,-2,-1)])

if __name__=='__main__':
    run()
