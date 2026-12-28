"""All labeled assignments tabulated once per vector of scores and weights."""
from itertools import product,combinations_with_replacement
from support import Projection

def run(k,n):
    tested=feasible=levels=triples=0
    words=[(a,tuple(a.count(i) for i in range(k))) for a in product(range(k),repeat=n)]
    cases=[(False,w) for w in combinations_with_replacement((1,2),n)]+[(True,(2,)*n)]
    for s in product((-1,0,1),repeat=k):
        for free,weights in cases:
            v=[max(0,x) if free else x for x in s]
            best={}
            for a,hist in words:
                score=sum(w*v[j] for w,j in zip(weights,a))
                best[hist]=max(best.get(hist,-100),score)
            for c in product(range(3),repeat=k):
                table=[{} for i in range(k)]
                for add,objective in best.items():
                    final=[x+y for x,y in zip(c,add)]
                    q=max(final)
                    m=final.index(q)
                    table[m][q]=max(objective,table[m].get(q,-100))
                for m,truth in enumerate(table):
                    tested+=1
                    p=Projection(c,m,weights,v)
                    actual={q:p.at(q) for q in range(p.low,p.high+1)}
                    assert actual==truth,(s,weights,c,m,truth,actual)
                    if not truth:
                        continue
                    feasible+=1
                    levels+=len(truth)
                    for q in range(p.low+1,p.high):
                        triples+=1
                        assert truth[q-1]+truth[q+1]<=2*truth[q]
                    assert p.maximum()==max(truth.values())
    print(k,n,tested,feasible,levels,triples,flush=True)
print('K n cases feasible fixed_counts second_differences')
for k in (3,4):
    for n in (1,2,3,4):
        run(k,n)
