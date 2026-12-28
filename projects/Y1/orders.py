"""Integer scoring and direct admissibility. Depth anchor uses only A,D."""
from itertools import combinations,permutations
import csv

labels='ABCD'
allorders=list(permutations(range(4)))
anchored=[o for o in allorders if o.index(0)<o.index(3)]
triples={o:list(combinations(o,3)) for o in allorders}


def orderstr(o):
    return ''.join(labels[i] for i in o)


def valid(table):
    totals=list(map(sum,table))
    assert all(totals) and all(v>=0 and int(v)==v for row in table for v in row)
    ok=[]
    for order in allorders:
        if all(m[j]*totals[i]>=m[i]*totals[j] or m[j]*totals[k]>=m[k]*totals[j]
               for i,j,k in triples[order] for m in zip(*table)):
            ok.append(order)
    assert all(o[::-1] in ok for o in ok)
    return [o for o in ok if o in anchored]


def direction(order):
    return 'BC' if order.index(1)<order.index(2) else 'CB'


def status(orders):
    keys=set(map(direction,orders))
    return 'none' if not keys else ('both' if len(keys)>1 else keys.pop())


def cost(X,Y):
    assert len(X)==len(Y)==4
    assert list(map(sum,X))==list(map(sum,Y))
    assert all(len(a)==len(b) for a,b in zip(X,Y))
    return sum(max(a-b,0) for x,y in zip(X,Y) for a,b in zip(x,y))


def data():
    with open('Nelson.csv') as f:
        records=list(csv.DictReader(f))
    keys=['Biscuit','Type_I','Type_II_Red','Type_II_Yellow','Type_II_Gray','Type_III']
    rows={int(d['Depth']):tuple(int(d[k]) for k in keys) for d in records}
    assert len(records)==len(rows)==10
    for mode in ('six','pooled'):
        for depths in combinations(sorted(rows,reverse=True),4):
            table=tuple(rows[x] for x in depths)
            if mode=='pooled':
                table=tuple((b,i,r+y+g,t) for b,i,r,y,g,t in table)
            yield mode,'-'.join(map(str,depths)),table
