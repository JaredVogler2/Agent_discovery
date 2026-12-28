"""Two-world interval intersection, with exact primal and dual certificates."""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
import csv
from scipy.optimize import linprog
import numpy as np

modes='main known_q known_d drift extra double asymmetric'.split()

@lru_cache(None)
def solve(events,mode):
    eta=F(1,2) if mode=='double' else F(1,4)
    extra=F(3,20) if mode=='extra' else F(0)
    qrange=F(0) if mode=='known_q' else F(1,2)
    bands=(4,4) if mode=='known_d' else (3,5)
    # Coordinates eps, A0, A1, P0, P1, [negative P0, P1], h or h_i.
    start=7 if mode=='asymmetric' else 5
    n=start+(len(events) if mode=='drift' else 1)
    rows=[]
    def add(coeff,rhs):
        rows.append(([F(coeff.get(j,0)) for j in range(n)],F(rhs)))
    add({0:-1},0)
    for j in (1,2):
        add({j:1},F(6,5))
        add({j:-1},-F(4,5))
        for k in range(j+2,start,2):
            add({k:1,j:-bands[1]},0)
            add({k:-1,j:bands[0]},0)
    for k in range(start,n):
        add({k:1},qrange)
        add({k:-1},qrange)
    indices=[]
    for i,(s,D) in enumerate(events):
        h=start+i if mode=='drift' else start
        j=5 if mode=='asymmetric' and s<0 else 3
        indices.append((s,D,h,j))
        for sign in (1,-1):
            row={0:-2,j:sign*s,j+1:-sign*s,2:sign,h:-sign*D}
            g=2 if sign*s>0 else 1
            row[g]=row.get(g,0)-eta
            add(row,2*extra)
    mat,rhs=zip(*rows)
    c=[1]+[0]*(n-1)
    res=linprog(c,np.array(mat,float),np.array(rhs,float),bounds=(None,None),method='highs')
    assert res.success
    rational=lambda x:F(float(x)).limit_denominator(10**6)
    x=list(map(rational,res.x))
    y=list(map(rational,res.ineqlin.marginals))
    def dot(a,b):
        return sum(i*j for i,j in zip(a,b) if i and j)
    assert all(dot(a,x)<=b for a,b in rows)
    assert max(y)<=0 and [dot(a,y) for a in zip(*mat)]==c and dot(y,rhs)==x[0]
    # Recover observations, overshoots, common endpoint errors and prior states.
    traces=[]
    for s,D,h,j in indices:
        widths=[x[j+b]/x[b+1] for b in (0,1)]
        weights=[(1+x[h])/2,(1-x[h])/2]
        eps=x[0]+extra
        anchor=[s*x[j+b]-x[b+1]*b-weights[b]*D for b in (0,1)]
        L=max(v+min(0,s)*eta*x[b+1]-eps for b,v in enumerate(anchor))
        histories=[]
        for b in (0,1):
            A=x[b+1]
            d=widths[b]
            q=weights[b]
            o=min(eta,max(0,s*(L-anchor[b])/A))
            u=s*(d+o)-b
            prior=u-2*s*eta
            e=L-A*u+q*D
            assert abs(prior+b)<d<=s*(u+b)
            assert abs(e)<=eps and A*u+(1-q)*D+e==L+D
            histories.extend((A,d,q,o,u,prior,e))
        traces.append([s,D,L,L+D,*histories])
    return x[0],traces

def balance(events):
    p=[D for s,D in events if s==1]
    n=[D for s,D in events if s==-1]
    return bool(p and n and min(p)+min(n)<=0<=max(p)+max(n))

if __name__=='__main__':
    keys=Counter()
    counts=Counter()
    with open('inputs.csv') as inp,open('margins.csv','w') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow(['id','balanced',*modes,'lower_only','free_shift'])
        for row in csv.DictReader(inp):
            seq=tuple(zip(*(map(int,row[h].split()) for h in ('signs','contrasts'))))
            key=tuple(sorted(set(seq)))
            keys[key]+=1
            margins=[solve(key,m)[0] for m in modes]
            for m,v in zip(modes,margins):
                counts[m,len(seq),v]+=1
            writer.writerow([row['id'],int(balance(key)),*margins,0,0])
    print('records',sum(keys.values()),'unique event subsets',len(keys))
    for mode in modes:
        print(mode,sorted(set(v for m,n,v in counts if mode==m)))
        for n in range(1,5):
            c=Counter({v:count for (m,k,v),count in counts.items() if m==mode and k==n})
            print(n,'zero',c[0],'above .2',sum(t for v,t in c.items() if v>F(1,5)),'maximizers',c[max(c)],'max',max(c))
    with open('witness.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['case','epsilon','sign','D','L','U',*[k+str(b) for b in (0,1) for k in ['A','d','q','o','u','previous','error']]])
        for k,seq in enumerate([((1,-4),(1,4)),((1,4),(-1,4)),((1,4),(-1,-4)),((1,-4),(1,4),(-1,0))],1):
            v,trace=solve(seq,'main')
            print(seq,v)
            writer.writerows([k,v,*r] for r in trace)
    print('maximum criterion failures',sum(not ((solve(k,'main')[0]==F(11,40))==balance(k)) for k in keys))
