"""Registered exhaustive and constructed tests. No random numbers."""
from itertools import combinations_with_replacement,product,permutations
from collections import Counter,defaultdict
from fractions import Fraction as Q
from solver import Box,arcs,solve
import csv


def direct(x):
    # Independently enumerate all distinct realizable discharge preorders.
    # A third-unit grid can place up to two interior observations between
    # tied integer endpoints, and three ordered values if unpinned.
    steps=[range(p.a*3,p.b*3+1) for p in x]
    best=None
    for q in product(*steps):
        v=max([Q(0)]+[Q(p.L-r.U,abs(p.t-r.t)) for i,p in enumerate(x)
                    for j,r in enumerate(x) if i!=j and q[i]<=q[j] and p.L>r.U])
        if best is None or v<best:best=v
        if not best:break
    return best


def cycles(x):
    # Generate all simple cycles independently, including distinct parallel edges.
    n=len(x)
    graph=defaultdict(list)
    for i,j in permutations(range(n),2):
        d=abs(x[i].t-x[j].t)
        if abs(i-j)==1:graph[i,j].append((0,0,d))
        if x[j].b<=x[i].a:graph[i,j].append((x[j].L-x[i].U,d,0))
    for m in range(2,n+1):
        for v in permutations(range(n),m):
            if v[0]!=min(v):continue
            for es in product(*(graph[i,j] for i,j in zip(v,v[1:]+v[:1]))):
                yield tuple(map(sum,zip(*es)))


def small():
    boxes=list(combinations_with_replacement(range(3),2))
    counts=Counter()
    with open('tiny.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['q0','h0','q1','h1','q2','h2','F','C','R'])
        for specs in product(boxes,repeat=6):
            x=[Box(t,*specs[2*i],*specs[2*i+1]) for i,t in enumerate([0,1,3])]
            F,C,R=solve(x)[:3]
            assert F==direct(x)
            ratios=list(cycles(x))
            assert all(g<=0 for g,u,v in ratios if v==0)
            assert C==max([Q(0)]+[Q(g,v) for g,u,v in ratios if v])
            assert R==max([Q(0)]+[(g-v*F)/(u-v) for g,u,v in ratios if u>v])
            counts['total']+=1
            counts['positive']+=F>0
            counts['different']+=C>F
            w.writerow([*(''.join(map(str,h)) for h in specs),F,C,R])
    print('three observations',counts)


def family(k,M):
    x=[]
    for i in range(k):
        q=2*i+1
        h=10*k*i
        x.extend([Box(i*M,q,q,h+1,h+1),Box(((i+1)%k)*M+1,q+1,q+1,h,h)])
    return sorted(x)


def pattern(v):
    return ' '.join(f'{i}{"q" if flag else "t"}{j}' for i,j,flag in v)


def examples():
    rows=[]
    for k,M in product(range(2,11),[4,10,100]):
        x=family(k,M)
        F,C,R,pair,cc,rc,_,ci,ri=solve(x)
        assert F==Q(1,min(M+1,(k-1)*M-1)) and C==1 and sum(flag for _,_,flag in cc)==k
        # At C=1, all critical cycles must consist of tight edges.
        # Every tight cycle must use each within-pair comparison, as checked by
        # removing one such edge and detecting cycles in the tight subgraph.
        z=solve(x)[6]['common'][2]
        tight=[(i,j,o) for i,j,g,d,o in arcs(x) if z[j]-z[i]==g-(not o)*d]
        order=[e for e in tight if e[2] and abs(x[e[0]].a-x[e[1]].a)==1 and x[e[0]].L<x[e[1]].L]
        assert len(order)==k
        for edge in order:
            nodes=set(range(2*k))
            while nodes:
                new={j for i,j,o in tight if (i,j,o)!=edge and i in nodes and j in nodes}
                assert new!=nodes
                nodes=new
        rows.append([k,M,Q(1,M-1),int(F==Q(1,M-1)),F,C,R,pattern(cc),pattern(rc),ci,ri])
    with open('family.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['k','M','forecast_F','forecast_met','F','C','R','cycle_C','cycle_R','rounds_C','rounds_R'],*rows])
    print('F prediction failures',sum(1-r[3] for r in rows))
    print('families',len(rows),'all critical cycles require k comparisons')
    for drift in [0,1]:
        x=[Box(t,q,q,2*q+t*drift,2*q+t*drift) for t,q in enumerate([1,2,4,2,1])]
        F,C,R=solve(x)[:3]
        print('return pulse',drift,F,C,R)
        assert F==C==drift and R==0


if __name__=='__main__':
    examples()
    small()
