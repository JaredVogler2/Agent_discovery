"""Two independent tests: binary assignment traversal and integer cut optimization."""
import gzip,json,csv
from collections import Counter
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix

def reaches(edges,heights,cap):
    reached={0}
    arcs=[]
    for i,j in edges:
        assert abs(heights[i]-heights[j])<=cap
        if heights[i]>=heights[j]:arcs.append((i,j))
        if heights[j]>=heights[i]:arcs.append((j,i))
    while True:
        new=reached|{j for i,j in arcs if i in reached}
        if reached==new:return 1 in reached
        reached=new

def optimize(boxes,edges):
    n=len(boxes)
    low=[n*x for x,y in boxes]+[1,0]+[0]*(n-2)
    high=[n*y for x,y in boxes]+[1,0]+[1]*(n-2)
    m=2*n+1
    rows=[]
    lower=[]
    upper=[]
    def add(coefs,l,u):
        rows.extend((len(lower),i,a) for i,a in coefs.items())
        lower.append(l)
        upper.append(u)
    for i,j in edges:
        add({i:1,j:-1},-2*n,2*n)
        for a,b in [(i,j),(j,i)]:
            add({b:1,a:-1,n+a:-m,n+b:m},1-m,np.inf)
    ii,jj,v=zip(*rows) if rows else ([],[],[])
    mat=coo_matrix((v,(ii,jj)),shape=(len(lower),2*n))
    res=milp(np.zeros(2*n),integrality=1,bounds=Bounds(low,high),
             constraints=LinearConstraint(mat,lower,upper))
    if res.status==2:return None
    assert res.status==0,res.message
    x=np.rint(res.x).astype(np.int64)
    assert np.all(x>=low) and np.all(x<=high)
    z=mat@x
    assert np.all(z>=lower) and np.all(z<=upper)
    assert not reaches(edges,x[:n],2*n)
    return list(map(int,x[:n]))

def test(graph):
    n=graph['variables']
    edges,boxes=graph['edges'],graph['boxes']
    assert len({tuple(sorted(edge)) for edge in edges})==len(edges)
    valid=0
    for a in range(1<<n):
        values=[0]+[(a>>i)&1 for i in range(n)]
        sat=all(any(values[abs(lit)]==(lit>0) for lit in clause) for clause in graph['formula'])
        h=[p[values[owner]] for p,owner in zip(boxes,graph['owners'])]
        assert sat!=reaches(edges,h,2)
        valid+=sat
    witness=optimize(boxes,edges)
    assert bool(valid)==(witness is not None)
    return valid,witness

if __name__=='__main__':
    counts=Counter()
    with open('formula.csv','w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('variables mask vertices edges satisfiers avoiding_ticks'.split())
        for line in gzip.open('graphs.jsonl.gz','rt'):
            g=json.loads(line)
            valid,witness=test(g)
            counts[g['variables'],bool(valid)]+=1
            w.writerow([g['variables'],g['mask'],len(g['boxes']),len(g['edges']),valid,
                        '' if witness is None else ' '.join(map(str,witness))])
    print(counts)
