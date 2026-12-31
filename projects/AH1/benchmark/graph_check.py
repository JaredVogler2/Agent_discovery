"""Untimed regression for the general graph and path constructions."""
import csv
import json
from itertools import accumulate

from compare import ROOT, V, graph, highest


def archived(primary_only=False):
    with (ROOT/'profiles.csv').open(newline='') as f:
        grids=[list(map(int,r['grid_centi_C'].split())) for r in csv.DictReader(f)
               if r['status']=='eligible']
    if not primary_only:
        grids.append(list(accumulate([-150]*16+[50]*12+[-200]*12+[50]*24,initial=0)))
    p=(1,[50*i for i in range(65)],8,False)
    r=(-1,[-75*i for i in range(65)],4,True)
    for t in grids:
        for step,tol in [(2,10),(1,10),(4,10),(2,0)]:
            if primary_only and (step,tol)!=(2,10):
                continue
            box=[(v-tol,v+tol) if i%step==0 else (t[0]-tol-350*i,t[0]+tol+350*i)
                 for i,v in enumerate(t)]
            yield box,[(-350,350)]*64,[p,r,p],56


def pin_before_flood(case):
    """Re-tighten each suffix after pinning the first box to the required value."""
    boxes,edges,stages,H=case
    bounds=V.tight(boxes,edges)
    n=len(boxes)
    D=n+1
    y,cuts=[],[]
    for stage in stages:
        a=len(y)
        if a>H:
            break
        s,c,w,strict=stage
        L,U=V.oriented(bounds,stage)
        site=[(U[a],U[a])]+list(zip(L[a+1:],U[a+1:]))
        edge=[sorted(s*v+c[i+1]-c[i] for v in edges[i]) for i in range(a,n-1)]
        newL,newU=V.tight(site,edge)
        assert newU==U[a:] and newL[0]==U[a]
        shift=[0 if strict else i for i in range(n-a)]
        h=highest([D*t+q for t,q in zip(newL,shift)],
                  [D*t+q for t,q in zip(newU,shift)],0,w)
        for i,value in enumerate(h):
            y.append(s*(value-shift[i]-D*c[a+i]))
            if a+i<=H and all(value<t for t in h[i+1:i+w+1]):
                cuts.append(a+i)
                break
        else:
            break
    y.extend(s*(L[i]-c[i])*D for i in range(len(y),n))
    return cuts,y,D


def check(stream):
    passed=skipped=bad_edges=complete=bad_complete=0
    for case in stream:
        ref=V.construct(case)
        if ref is None:
            skipped+=1
            continue
        V.replay(case,ref)
        for path in (True,False):
            ans=graph(case,path=path)
            V.replay(case,ans)
            assert ans[0]==ref[0]
        pinned=pin_before_flood(case)
        V.replay(case,pinned)
        assert pinned[0]==ref[0]
        raw,y,D=graph(case,reset=False)
        full=len(raw)==len(case[2])
        complete+=full
        assert raw==ref[0]
        if any(not lo*D<=v-u<=hi*D for (lo,hi),u,v in zip(case[1],y,y[1:])):
            bad_edges+=1
            bad_complete+=full
        else:
            V.replay(case,(raw,y,D))
        passed+=1
    return dict(feasible=passed,infeasible_skipped=skipped,unanchored_edge_violations=bad_edges,
                complete=complete,unanchored_violations_on_complete=bad_complete)


def primary_failures():
    with (ROOT/'profiles.csv').open(newline='') as f:
        keys=[(r['station'],r['date']) for r in csv.DictReader(f) if r['status']=='eligible']
    out=[]
    for (station,date),case in zip(keys,archived(True),strict=True):
        if V.tight(*case[:2]) is None:
            continue
        cuts,y,D=graph(case,reset=False)
        _,z,E=graph(case)
        assert D==E
        for i,((lo,hi),u,v) in enumerate(zip(case[1],y,y[1:])):
            if not lo*D<=v-u<=hi*D:
                assert i in cuts
                out.append(dict(station=station,date=date,cuts=cuts,edge_from=i,
                                denominator=D,raw_step_centi_C_num=v-u,
                                anchored_step_centi_C_num=z[i+1]-z[i]))
    return out


def example():
    case=([(0,0),(0,1),(1,2),(2,2),(1,1)], [(-1,1)]*4,
          [(s,[0]*5,1,True) for s in (1,-1)],3)
    profiles={}
    for reset,target in [(False,[0,0,2,2,1]),(True,[0,0,1,2,1])]:
        ans=graph(case,reset=reset)
        cuts,y,D=ans
        assert cuts==[1,3] and y==[D*t for t in target]
        if reset:
            V.replay(case,ans)
        profiles['anchored' if reset else 'raw']=target
    return dict(cuts=cuts,**profiles)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print(json.dumps(dict(example=example(),factorial=check(V.tiny()),
                          seeded=check(V.random_cases(1500)),archive=check(archived()),
                          primary_subset=check(archived(True)),
                          primary_edge_failures=primary_failures()),
                     sort_keys=True,indent=2))
