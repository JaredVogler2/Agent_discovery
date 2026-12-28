"""Adaptive diagnostics on identifier conventions and unavoidable losses."""
import re,sys
from collections import Counter,defaultdict
from analyze import read,aggregate,YEARS,emit


def normalized(text):
    return re.sub(r'-([0-9]+)$',lambda x:'-'+str(int(x[1])),text)


def links(stage,maps):
    for year,v in zip(YEARS[stage],maps):
        codes={r['label'] for r in v}
        print(year,'excess after normalization',len(codes)-len(set(map(normalized,codes))))
    left=defaultdict(set)
    for r in maps[0]:
        if r['label']: left[normalized(r['label'])].add(r['label'])
    rows=read(stage+'-record-0')
    for col in (['label','parent'] if stage=='dev' else ['label']):
        counts=Counter()
        for r in rows:
            x=maps[0][int(r['a'])-1]['label']
            y=maps[1][int(r['b'])-1][col]
            key=normalized(y)
            if not y: tag='missing'
            elif not left[key]: tag='unresolved'
            elif len(left[key])>1: tag='ambiguous'
            elif x in left[key]: tag='agrees'
            else: tag='disagrees'
            counts[tag]+=int(r['n'])
        n=sum(counts.values())
        print(col, sorted(counts.items()),'raw, linked ratios',counts['agrees']/n,
              counts['agrees']/(counts['agrees']+counts['disagrees']))


def contributions(data,codes,side):
    total=Counter()
    candidates=defaultdict(Counter)
    for pair,n in data.items():
        if len(pair[side])!=1: continue
        a=pair[side][0]
        total[a]+=n
        for y in pair[1-side]: candidates[a][y]+=n
    output=[]
    for a,c in candidates.items():
        loss=total[a]-max(c.values())
        detail=' '.join(f'{codes[1-side][y]}:{n}' for y,n in sorted(c.items(),key=lambda v:(-v[1],v[0])))
        if loss: output.append((loss,codes[side][a],total[a],detail))
    return sorted(output,key=lambda z:(-z[0],z[1]))


def components(data,edges):
    adj=defaultdict(set)
    for a,b in data:
        for x in a:
            for y in b:
                adj[x].add(-y)
                adj[-y].add(x)
    root={}
    for x in sorted(adj):
        if x in root: continue
        stack=[x]
        while stack:
            y=stack.pop()
            if y not in root:
                root[y]=x
                stack.extend(adj[y])
    loss=Counter()
    area=Counter()
    for (a,b),n in data.items():
        k=root[a[0]]
        area[k]+=n
        if not any((x,y) in edges for x in a for y in b): loss[k]+=n
    return sorted([(loss[k],n) for k,n in area.items()],reverse=True)


def main(stage):
    maps=[read(stage+'-'+str(y)) for y in YEARS[stage]]
    codes=[{int(r['id']):r['label'] for r in v} for v in maps]
    links(stage,maps)
    data=aggregate(read(stage+'-base-40'),'n')
    def mainrow(r): return (r['grid'],r['radius'],r['column'])==('base','40','n')
    edges={(int(r['a']),int(r['b'])) for r in read(stage+'-matching') if mainrow(r)}
    exact=int(next(r for r in read(stage+'-results') if mainrow(r))['lost'])
    pieces=components(data,edges)
    assert sum(x for x,n in pieces)==exact
    emit(stage+'-components','lost common',pieces)
    print('components, largest loss component (loss, common), remaining loss',len(pieces),pieces[0],exact-pieces[0][0])
    table=[]
    floors=[]
    for i,name in enumerate(['old','new']):
        rows=contributions(data,codes,i)
        bound=sum(r[0] for r in rows)
        assert bound<=exact
        table.extend((name,*r) for r in rows)
        floors.append((bound,-i,rows))
        print(name,bound,bound/exact,'top 5',rows[:5])
    emit(stage+'-contributors','side loss id singleton_cells options',table)
    bound,side,rows=max(floors)
    for k in (1,5):
        top=sum(r[0] for r in rows[:k])
        print('stronger side',-side,'top',k,'loss fraction of floor and remainder',top,top/bound,bound-top)


if __name__=='__main__': main(sys.argv[1])
