"""Test prescribed route classification against all two-anchor probes."""
from itertools import product
import csv
from collections import Counter
from reach import grid,tighten

def routes(g,chain):
    for j,_,_ in g[chain[-1]]:
        if j not in chain:
            yield chain+[j]
            yield from routes(g,chain+[j])

def chain_levels(chain,L,U):
    states=set(range(L[chain[0]],U[chain[0]]+1))
    for i in chain[1:]:
        states={z for x in states for z in [x-1,x] if L[i]<=z<=U[i]}
    return states

def cost_ball(g,path,u,budget):
    seen={u}
    for k in range(budget+1):
        if k:seen.update({y for x in seen for y,_,_ in g[x]})
        for x,y in zip(path,path[1:]):
            if x in seen:seen.add(y)
    return seen

def test(rows,w):
    g=grid(rows,3,lambda x,y:(1,0))
    V=range(len(g))
    d=[[abs(x//3-y//3)+abs(x%3-y%3) for y in V] for x in V]
    probes=[]
    for u,v in product(V,repeat=2):
        for t in range(1,d[u][v]+1):
            lo,hi=[0]*len(g),[t]*len(g)
            lo[v]=t
            hi[u]=0
            probes.append((u,v,t,*tighten(g,lo,hi)))
    totals=Counter()
    for start in V:
        for path in routes(g,[start]):
            E=[[min(d[u][v],min(d[u][x]+max(0,i-j)+d[y][v]
                                for i,x in enumerate(path) for j,y in enumerate(path)))
                for v in V] for u in V]
            bad=any(E[x][z]>E[x][y]+E[y][z] for x,y,z in product(V,repeat=3))
            misses=[]
            for u,v,t,L,U in probes:
                local=bool(chain_levels(path,L,U))
                whole=v not in cost_ball(g,path,u,t-1)
                assert local==(E[u][v]>=t)
                assert not whole or local
                if local and not whole:misses.append((u,v,t))
            assert bad==bool(misses)
            length=len(path)-1
            totals[length,bad]+=1
            w.writerow([rows,''.join(map(str,path)),int(bad),len(misses),*list(misses[0] if misses else ('','',''))])
            if path==[0,1,2,5,4,3]:print(rows,'original',bad)
            if bad and sum(totals[l,True] for l in V)==1:print(rows,'first',path,misses[0])
    print(rows,'probes per path',len(probes),'length, paths, defective')
    for i in V[1:]:print(i,totals[i,False]+totals[i,True],totals[i,True])

def example():
    g=grid(3,3,lambda x,y:(1,0))
    path=[0,1,2,5,8,7,6,3]
    lo,hi=[0]*9,[2]*9
    lo[1]=2
    hi[6]=0
    assert chain_levels(path,*tighten(g,lo,hi))
    valid=whole=0
    for h in product(*(range(l,u+1) for l,u in zip(lo,hi))):
        if all(abs(h[x]-h[y])<=1 for x in range(9) for y,_,_ in g[x]):
            valid+=1
            whole+=all(h[x]>=h[y] for x,y in zip(path,path[1:]))
    print('example',valid,whole)
    assert valid>0 and whole==0

if __name__=='__main__':
    example()
    with open('paths.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('rows chain defect discrepancies first_u first_v first_t'.split())
        for n in (2,3):test(n,w)
