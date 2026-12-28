from orders import data,valid,status,triples,anchored,direction,orderstr
from optimize import solve
import json
from collections import Counter


def blockers(X,order):
    N=list(map(sum,X))
    for i,j,k in triples[order]:
        for t in [0,1,5]:
            if (X[i][t]*N[j]>X[j][t]*N[i] and X[k][t]*N[j]>X[j][t]*N[k]):
                return (i,j,k,t)
    return None


def run():
    counts=Counter()
    with open('color.jsonl','w') as f:
        for mode,d,X in data():
            if mode!='six':
                continue
            st=status(valid(X))
            if st not in ['BC','CB']:
                continue
            excluded={orderstr(o):blockers(X,o) for o in anchored if direction(o)!=st}
            result=dict(depths=d,original=st,blocked=excluded)
            if all(excluded.values()):
                counts['immovable']+=1
            else:
                for name in ('possible','forced'):
                    sol=solve(X,st,name=='forced',fixed=(0,1,5))
                    if not sol:
                        counts[name+' impossible']+=1
                        result[name]=None
                    else:
                        lo,k,W,final=sol
                        assert all(x[t]==y[t] for x,y in zip(W,X) for t in (0,1,5))
                        counts[name+' feasible']+=1
                        result[name]=dict(lower=lo,cost=k,table=W,orders=list(map(orderstr,final)))
            f.write(json.dumps(result)+'\n')
    print(counts)


if __name__=='__main__':
    run()
