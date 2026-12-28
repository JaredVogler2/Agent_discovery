"""One family split or merger. Exact optimization for six-order regions."""
from audit import ORDERS, Counter, F, csv, defaultdict, js, optimize, product, save, top
from itertools import combinations

def pack(blocks):
    # size -> (minimum margin, constituent genera)
    out={0:(0,())}
    for key,n,c in blocks:
        for a,(b,names) in list(out.items()):
            v=(b+c,names+(key,))
            if a+n not in out or out[a+n]>v:out[a+n]=v
    return out

def test():
    for counts in product((-2,0,2),repeat=5):
        blocks=list(zip('abcde',[2,2,3,4,5],counts))
        check={}
        for flags in product((0,1),repeat=5):
            active=[v for v,f in zip(blocks,flags) if f]
            k=sum(v[1] for v in active)
            item=(sum(v[2] for v in active),tuple(v[0] for v in active))
            check[k]=min(check.get(k,item),item)
        assert check==pack(blocks)
    print('synthetic partitions passed',3**5)

def scenarios(rows):
    out=[]
    for area in sorted(set(r['area'] for r in rows)):
        blocks=defaultdict(lambda:defaultdict(Counter))
        fam=defaultdict(Counter)
        for r in rows:
            if r['area']==area and r['order'] in ORDERS:
                blocks[r['family']][r['genus']][r['order']]+=1
                fam[r['family']][r['order']]+=1
        def totals(w):return {o:sum(v[o]*w[sum(v.values())] for v in fam.values()) for o in ORDERS}
        size={f:sum(d.values()) for f,d in fam.items()}
        initial=top(totals(defaultdict(lambda:1)))
        endpoint=top(totals({n:F(1,n) for n in size.values()}))
        if initial!=endpoint or len(initial)>1:continue
        lead=initial[0]
        best={}
        splits=sum(2**(len(d)-1)-1 for d in blocks.values())
        for rival in ORDERS:
            if rival==lead:continue
            diff=lambda x:x[lead]-x[rival]
            c=Counter()
            for f,x in fam.items():c[size[f]]+=diff(x)
            def consider(model,keys,old,new):
                v=c.copy()
                for f in old:v[size[f]]-=diff(fam[f])
                for b in new:v[sum(b.values())]+=diff(b)
                low,w=optimize(v)
                if model in best and low>=best[model][0]:return
                modified=[d for f,d in fam.items() if f not in old]+new
                def actual(weight):
                    return {o:sum(y[o]*weight(sum(y.values())) for y in modified) for o in ORDERS}
                a=actual(lambda n:w[n])
                b=actual(lambda n:F(1,n))
                assert diff(a)==low
                best[model]=[low,lead,rival,js(old),js(keys),js([sum(b.values()) for b in new]),
                             js(w),js(top(a)),js(top(b)),js(a)]
            for f in sorted(fam):
                table=pack([(g,sum(x.values()),diff(x)) for g,x in sorted(blocks[f].items())])
                for n,(_,chosen) in table.items():
                    if 0<n<=size[f]//2:
                        part=sum((blocks[f][g] for g in chosen),Counter())
                        consider('split',chosen,[f],[part,fam[f]-part])
            for f,g in combinations(sorted(fam),2):
                consider('merge',[],[f,g],[fam[f]+fam[g]])
        for group,v in best.items():
            out.append([area,group,len(fam),sum(len(b)>1 for b in blocks.values()),splits,*v])
            print(area,group,*v[:4],*v[5:9])
        if area=='Papunesia':threshold(fam,blocks)
    save('refine','area change families splittable all_splits min_margin leader rival old smaller_genera sizes weights winners endpoint totals',out)

def threshold(families,blocks):
    f='Trans-New Guinea'
    assert families[f]==Counter(SOV=68)
    # Pigeonhole lower bound ceil(68/31). Give an explicit balanced packing.
    bins=[[] for _ in range(3)]
    totals=[0,0,0]
    for g,v in sorted(blocks[f].items(),key=lambda pair:-pair[1]['SOV']):
        i=totals.index(min(totals))
        bins[i].append(g)
        totals[i]+=v['SOV']
    assert max(totals)<=31
    grp={k:v for k,v in families.items() if k!=f}
    grp.update({str(i):Counter(SOV=n) for i,n in enumerate(totals)})
    scores=sum(grp.values(),Counter())
    minimum=min((scores['SOV']-scores[o]-(v['SOV']-v[o])*(1-F(1,sum(v.values()))),k,o)
                for k,v in grp.items() for o in ORDERS if o!='SOV')
    assert minimum[0]>0
    print('TNG groups',totals,bins,'worst after a single switch',minimum)

if __name__=='__main__':
    test()
    with open('raw.csv') as f:scenarios(list(csv.DictReader(f)))
