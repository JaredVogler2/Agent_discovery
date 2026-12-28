"""Secondary N1 stress test. LP generates witnesses verified in exact arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter,defaultdict
import csv
import numpy as np
from scipy.optimize import linprog
from algebra import features,sign,add,neg,exact
from ordinal import arcs,pierce
from simulate import ROOT
from study import write,wilson

def radial(times,width):
    return int(len(pierce(arcs([t-width for t in times],[t+width for t in times])))>1)

def diameters(times,width):
    m=len(times)//2
    pairs=list(zip(times[:m],times[m:]))
    return int(min(map(max,pairs))+2*width<max(map(min,pairs)))

@lru_cache(None)
def embedding(n):
    t=2*np.pi*np.arange(n)/n
    return np.stack((np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)),axis=1)

def primal_test(coef,edges,n):
    scores=[]
    for i in range(n):
        scores.append(tuple(sum(a*b for a,b in zip(row,coef)) for row in zip(*features(i,n))))
    return all(sign(add(scores[j],neg(scores[i])))>0 for i,j in edges)

def harmonic(times,width):
    n=len(times)
    edges=[(i,j) for i,a in enumerate(times) for j,b in enumerate(times) if a+2*width<b]
    if not edges:
        return 0,'0 0 0 0',None
    X=embedding(n)
    l,r=np.array(edges).T
    G=X[r]-X[l]
    sol=linprog([0,0,0,0,-1],A_ub=np.column_stack((-G,np.ones(len(G)))),
                b_ub=np.zeros(len(G)),bounds=[(-1,1)]*4+[(None,None)],method='highs-ds')
    if not sol.success:
        return -1,'',None
    minimum=float(np.min(G@sol.x[:4]))
    if minimum>1e-8:
        z=tuple(round(float(a)*10**12) for a in sol.x[:4])
        if primal_test(z,edges,n):
            return 0,' '.join(map(str,z)),minimum
    dual=-sol.ineqlin.marginals
    residual=max(float(np.max(abs(G.T@dual))),abs(float(dual.sum())-1),-float(dual.min()))
    support=tuple(edge for edge,w in zip(edges,dual) if w>1e-10)
    if residual<=1e-8 and exact(support,n):
        return 1,' '.join(f'{i}-{j}' for i,j in support),residual
    return -1,'',residual

def cardinal():
    for width in (0,F(1,2)):
        counts=Counter()
        for times in product(range(4),repeat=4):
            flag,_,_=harmonic(times,width)
            counts[flag,radial(times,width),diameters(times,width)]+=1
            assert flag==0
            # Explicit solution from exact interpolation of all four input levels.
            a,b,c,d=times
            z=(2*(a-c),2*(b-d),a+c-b-d,0)
            assert primal_test(z,[(i,j) for i,x in enumerate(times) for j,y in enumerate(times) if x<y],4)
        print('cardinal',width,counts)
    for k,j in product((F(1,10),F(1,5),F(1,3)),(1,4,10,16)):
        cutoff=k/(1-k)
        for r in ((1-F(1,2**j))*cutoff,cutoff):
            d=[(1-k)*(x-r)**2+(1+k)*y*y for x,y in ((1,0),(0,1),(-1,0),(0,-1))]
            assert diameters(d,0)==int(r<cutoff)

def main():
    data=[]
    detail=defaultdict(list)
    summary=[]
    checks=defaultdict(list)
    with (ROOT/'ellipse_raw.csv').open() as fp:
        for row in csv.DictReader(fp):
            t=list(map(int,row['seconds'].split()))
            iso20=radial(t,20)
            iso140=radial(t,140)
            fits,proof,error=harmonic(t,20)
            veto=diameters(t,20)
            either=max(fits,veto) if fits!=-1 or veto else -1
            key=tuple(int(row[k]) for k in ('anisotropic','sources','separation','delay'))
            detail[key].append((iso20,iso140,fits,veto,either))
            checks[key[:2]].append(detail[key][-1])
            data.append([row['scene'],key[0],iso20,iso140,fits,veto,either,proof,error])
    write('certificates.csv','scene anisotropic iso20 iso140 harmonic antipodal union witness numeric',data)
    for key,rows in sorted(detail.items()):
        n=len(rows)
        for i,label in enumerate(('iso20','iso140','harmonic','antipodal','union')):
            hits=sum(r[i]==1 for r in rows)
            unresolved=sum(r[i]<0 for r in rows)
            gains=sum(r[4]==1 and r[i]==0 for r in rows)
            losses=sum(r[4]==0 and r[i]==1 for r in rows)
            summary.append([*key,label,n,hits,unresolved,gains,losses,*wilson(hits,n)])
    write('ellipse_summary.csv','anisotropic sources separation delay method n reject unresolved union_only method_only lo hi',summary)
    for key,rows in sorted(checks.items()):
        print(key,'n',len(rows),'unresolved',sum(r[2]<0 for r in rows),
              'reject',*[sum(x==1 for x in col) for col in zip(*rows)],
              'union gains/losses vs widened',sum(r[4]==1 and r[1]==0 for r in rows),
              sum(r[4]==0 and r[1]==1 for r in rows))

if __name__=='__main__':
    cardinal()
    main()
