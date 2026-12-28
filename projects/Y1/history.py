"""Compare source policies without assigning probabilities to any policy."""
import csv,itertools
from collections import defaultdict, Counter
from orders import valid,status


def scenario(flags,biscuit,pool):
    idx={(9,0):0,(10,0):1,(6,5):2}
    result={}
    with open('original.csv') as file:
        for row in list(csv.reader(file))[1:]:
            i=int(row[0])
            a=[]
            for j,v in enumerate(row[3:]):
                assert v.endswith('?')==((i,j) in idx)
                if v.endswith('?'):
                    v=flags[idx[i,j]]
                a.append(int(v or 0))
            if pool:
                a=a[:2]+[sum(a[2:5])]+a[5:]
            result[i]=tuple(a if biscuit else a[1:])
    return result


def enumerate_orders(table):
    N={i:sum(v) for i,v in table.items()}
    values=set(table)
    ok={(i,j,k):all(b*N[i]>=a*N[j] or b*N[k]>=c*N[j]
                   for a,b,c in zip(table[i],table[j],table[k]))
        for i,j,k in itertools.permutations(values,3)}
    def grow(path):
        if len(path)>=4 and path.index(max(path))<path.index(min(path)):
            yield path
        for k in sorted(values.difference(path)):
            if all(ok[i,j,k] for i,j in itertools.combinations(path,2)):
                yield from grow(path+(k,))
    return list(grow(()))


def main():
    with open('scenarios.csv','w') as f,open('longest.csv','w') as g,open('classifications.csv','w') as h:
        panel,orders,full=[csv.writer(x,lineterminator='\n') for x in (f,g,h)]
        panel.writerow('coding flags none both BC CB length orders subsets depth_orders'.split())
        orders.writerow('coding flags sequence'.split())
        full.writerow('coding flags depths status'.split())
        for code,biscuit,pool in (('six',1,0),('pooled',1,1),('five',0,0),('three',0,1)):
            census=defaultdict(set)
            lengths=[]
            for flags in itertools.product('01',repeat=3):
                mask=''.join(flags)
                data=scenario(flags,biscuit,pool)
                feasible=enumerate_orders(data)
                four={o for o in feasible if len(o)==4}
                counts=Counter()
                for d in itertools.combinations(range(10,0,-1),4):
                    V=valid([data[i] for i in d])
                    assert {tuple(d[j] for j in o) for o in V}=={o for o in four if set(o)==set(d)}
                    st=status(V)
                    census[d].add(st)
                    counts[st]+=1
                    full.writerow([code,mask,'-'.join(map(str,d)),st])
                L=max(map(len,feasible))
                lengths.append(L)
                best=[o for o in feasible if len(o)==L]
                for o in best:
                    orders.writerow([code,mask,'-'.join(map(str,o))])
                panel.writerow([code,mask,*(counts[k] for k in ('none','both','BC','CB')),L,len(best),
                                len({frozenset(o) for o in best}),sum(o==tuple(sorted(o,reverse=True)) for o in best)])
            print(code,'stable BC/CB',sum(v=={'BC'} for v in census.values()),sum(v=={'CB'} for v in census.values()),
                  'variable',sum(len(v)>1 for v in census.values()),
                  'switches',sum({'BC','CB'}<=v for v in census.values()),'lengths',sorted(set(lengths)))


if __name__=='__main__':
    main()
