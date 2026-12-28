"""Compute optimal and relaxed loss counts and original-label baselines."""
import csv,sys
from collections import Counter
from itertools import product
from grid import emit
from extract import GRIDS,YEARS
from solve import solve


def read(name):
    with open(name+'.csv') as f: return list(csv.DictReader(f))


def aggregate(rows,column):
    out=Counter()
    for r in rows:
        parse=lambda k:tuple(map(int,r[k].split()))
        n=int(r[column])
        if n: out[parse('L'),parse('R')]+=n
    return out


def component_types(rows):
    # Separate old/new namespaces even for matching SGI strings.
    root={}
    def find(x):
        root.setdefault(x,x)
        while x!=root[x]:
            x,root[x]=root[x],root[root[x]]
        return x
    for r in rows:
        x,y=int(r['a']),-int(r['b'])
        root[find(x)]=find(y)
    counts=Counter()
    for x in root: counts[find(x),x>0]+=1
    cells=Counter()
    for r in rows: cells[find(int(r['a']))]+=int(r['n'])
    tally=Counter()
    area=Counter()
    for k,n in cells.items():
        typ={(False,False):'single',(False,True):'split',(True,False):'merge',(True,True):'many'}[
                counts[k,True]>1,counts[k,False]>1]
        tally[typ]+=1
        area[typ]+=n
    return [(tag,tally[tag],area[tag]) for tag in ('single','split','merge','many')]


def main(stage):
    def table(key): return read(f'{stage}-{key}')
    maps=[table(y) for y in YEARS[stage]]
    old,new=[{r['id']:r['label'] for r in m} for m in maps]
    rows=table('base-0')
    total=sum(int(r['n']) for r in rows)
    eq=sum(int(r['n']) for r in rows if old[r['a']] and old[r['a']]==new[r['b']])
    print('exact ID overlap, lost',eq,total-eq)
    if stage=='dev':
        missing=good=0
        for r in table('record-0'):
            a,b=maps[0][int(r['a'])-1],maps[1][int(r['b'])-1]
            if not b['parent']: missing+=int(r['n'])
            elif a['label']==b['parent']: good+=int(r['n'])
        print('parent overlap, missing field, other',good,missing,total-good-missing)
    print('components, common cells',component_types(rows))
    for tag,(pitch,_) in GRIDS.items():
        both=sum(int(r['n']) for r in table(tag+'-0'))
        for y,m in zip(YEARS[stage],maps):
            mask=sum(int(r[tag]) for r in m)
            empty=[r for r in m if not int(r[tag])]
            print(tag,y,'mask, only, empty records, vector m2 empty, vector m2 all',mask,mask-both,
                  len(empty),round(sum(float(r['area_m2']) for r in empty),3),
                  round(sum(float(r['area_m2']) for r in m),3))
    results=[]
    assignments=[]
    for tag in ['base','fine','shift','record']:
        pitch=10 if tag=='fine' else 20
        for d in ([0,20,40] if tag=='base' else [0,40]):
            rows=table(f'{tag}-{d}')
            for column in (['n','interior'] if tag=='base' and d==40 else ['n']):
                data=aggregate(rows,column)
                n=sum(data.values())
                score,chosen,upper=solve(data)
                relax,_,upper2=solve(data,True)
                assert score<=relax and relax==upper2
                print(tag,d,column,'n, loss, %, upper minus score, relaxation loss',
                      n,n-score,round((n-score)*100/n,6),upper-score,max(0,n-relax),flush=True)
                assignments.extend([tag,d,column,a,b] for a,b in sorted(chosen))
                results.append([tag,d,column,pitch,n,n-score,(n-score)/n,
                                (n-score)*pitch**2/1e6,score,upper,relax,max(0,n-relax)])
    emit(stage+'-results','grid radius column pitch common lost fraction lost_km2 optimum lp_upper relaxed relaxed_lost',results)
    emit(stage+'-matching','grid radius column a b',assignments)


if __name__=='__main__':main(sys.argv[1])
