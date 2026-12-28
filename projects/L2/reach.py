"""Graph certificates. Each adjacency entry is (neighbor, cap, minimum_drop)."""
import heapq

def grid(rows,cols,params):
    g=[[] for _ in range(rows*cols)]
    for i in range(len(g)):
        for j in (i+1 if (i+1)%cols else len(g),i+cols):
            if j<len(g):
                c,d=params(i,j)
                assert 0<=d<=c
                g[i].append((j,c,d))
                g[j].append((i,c,d))
    return g

def envelope(g,lower):
    """Maximum of lower cones, by a multi-source priority queue."""
    result=list(lower)
    q=[(-h,x) for x,h in enumerate(result)]
    heapq.heapify(q)
    while q:
        cost,x=heapq.heappop(q)
        if -cost!=result[x]:continue
        for y,c,_ in g[x]:
            val=-cost-c
            if val>result[y]:
                result[y]=val
                heapq.heappush(q,(-val,y))
    return result

def tighten(g,lo,hi):
    L=envelope(g,lo)
    U=[-x for x in envelope(g,[-x for x in hi])]
    return (L,U) if all(a<=b for a,b in zip(L,U)) else None

def propagate(g,lo,hi,sources):
    best=[None]*len(g)
    q=[]
    for x in sources:
        best[x]=hi[x]
        heapq.heappush(q,(-hi[x],x))
    while q:
        cost,x=heapq.heappop(q)
        if best[x]!=-cost:continue
        for y,_,drop in g[x]:
            offer=min(-cost-drop,hi[y])
            if offer>=lo[y] and (best[y] is None or offer>best[y]):
                best[y]=offer
                heapq.heappush(q,(-offer,y))
    return best

def walk(g,h,sources):
    reached=set(sources)
    stack=list(reached)
    while stack:
        x=stack.pop()
        for y,_,d in g[x]:
            if y not in reached and h[x]-h[y]>=d:
                reached.add(y)
                stack.append(y)
    return reached

def certify(g,L,U,sources):
    best=propagate(g,L,U,sources)
    h=[l if b is None else b for l,b in zip(L,best)]
    assert all(l<=x<=u for l,x,u in zip(L,h,U))
    assert all(abs(h[i]-h[j])<=c for i,links in enumerate(g) for j,c,_ in links)
    assert walk(g,h,sources)=={i for i,b in enumerate(best) if b is not None}
    return best,h
