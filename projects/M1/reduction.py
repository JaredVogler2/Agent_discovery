"""Uniform-cap graph encoding. No solver or interpretation in this file."""
from itertools import product,combinations
import json,gzip

def library(n):
    return [tuple(i*s for i,s in zip(ids,signs))
            for k in ([1,2] if n==2 else [3])
            for ids in combinations(range(1,n+1),k)
            for signs in product((-1,1),repeat=k)]

def encode(n,clauses):
    boxes=[(6*n,6*n),(0,0)]
    edges=[]
    owners=[0,0]
    def add(lo,hi,owner=0):
        boxes.append((lo,hi))
        owners.append(owner)
        return len(boxes)-1
    def join(x,y):
        # Connect fixed heights by nonincreasing steps at most two.
        a,b=boxes[x][0],boxes[y][0]
        assert a>=b
        while a-b>2:
            a-=2
            z=add(a,a)
            edges.append((x,z))
            x=z
        edges.append((x,y))
    base={i:6*(n-i)+1 for i in range(1,n+1)}
    hub={i:add(b+1,b+3,i) for i,b in base.items()}
    for c in clauses:
        prev=0
        for literal in c:
            i=abs(literal)
            b=base[i]
            if literal>0:
                a,x,z=add(b+4,b+4),add(b+3,b+5,i),add(b+3,b+3)
            else:
                a,x,z=add(b+1,b+1),add(b-1,b+1,i),add(b,b)
            join(prev,a)
            edges.extend([(a,x),(x,z),(x,hub[i])])
            prev=z
        join(prev,1)
    return dict(boxes=boxes,edges=edges,owners=owners)

if __name__=='__main__':
    with gzip.GzipFile('graphs.jsonl.gz','wb',mtime=0) as f:
        for n in (2,3):
            clauses=library(n)
            assert len(clauses)==8
            for mask in range(256):
                formula=[c for j,c in enumerate(clauses) if mask>>j&1]
                f.write((json.dumps(dict(variables=n,mask=mask,formula=formula,
                                         **encode(n,formula)),separators=(',',':'))+'\n').encode())
