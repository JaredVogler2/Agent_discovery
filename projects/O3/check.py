"""Synthetic integer contact checks, including all rank permutations."""
import csv,itertools
from collections import Counter,defaultdict
from math import factorial
import numpy as np

S=100000
C=180*S


def direct(x,a,u):
    """Count centers via union of accepted arcs then shrinking the connected runs."""
    def components(t):
        intervals=sorted((max(0,y-t),min(C,y+t)) for p in x for y in (p-C,p,p+C)
                         if y+t>=0 and y-t<=C)
        units=[]
        for l,r in intervals:
            if units and l<=units[-1][1]:
                units[-1][1]=max(r,units[-1][1])
            else:
                units.append([l,r])
        lengths=[r-l for l,r in units]
        if len(units)>1 and units[0][0]==0 and units[-1][1]==C:
            lengths[0]+=lengths.pop()
        return lengths
    return (sum(C if size==C else max(0,size-2*u) for size in components(a)),
            sum(components(a-u)))


def gaps(x):
    return tuple(b-a for a,b in zip(x,x[1:]+(x[0]+C,)))


def compare(x,a,u):
    A,P=direct(x,a,u)
    assert 0<=P<=A<=C
    total=sum(g-2*(a-u) for g in gaps(x) if 2*(a-u)<g<=2*a)
    assert total==A-P
    return A,P


def euler(n):
    coeff=[1]
    for m in range(2,n+1):
        v=[0]*m
        for j,c in enumerate(coeff):
            v[j]+=(j+1)*c
            v[j+1]+=(m-j-1)*c
        coeff=v
    return coeff


def law(g,t):
    n=len(g)
    if all(x==t for x in g):
        return {k+1:n*count for k,count in enumerate(euler(n-1))}
    i=next(i for i,x in enumerate(g) if x!=t)
    mass=[1]
    denom=1
    for is_tie,entries in itertools.groupby(g[i:]+g[:i],key=lambda x:x==t):
        if is_tie:
            m=len(list(entries))+1
            mass=np.convolve(mass,euler(m)).tolist()
            denom*=factorial(m)
    return {k:m*factorial(n)//denom for k,m in enumerate(mass)}


def change(g,t,i):
    n=len(g)
    x,y=g[i-1],g[i]
    m=factorial(n)
    if x+y==t:
        return {0:m//2,1:m//2}
    if x==y==t:
        if n==2:
            return {-1:m}
        return {0:m//6,-1:2*m//3,-2:m//6}
    if t in (x,y):
        return {0:m//2,-1:m//2}
    return {0:m}


def main():
    seen=set()
    counts=defaultdict(Counter)
    for n in range(2,7):
        ranks=np.array(list(itertools.permutations(range(n))),dtype=np.int64)
        for x in itertools.combinations(range(0,C,15*S),n):
            g=gaps(x)
            key=min(g[i:]+g[:i] for i in range(n))
            fresh=key not in seen
            seen.add(key)
            for t in range(30*S,91*S,15*S):
                a,u=t//2,t//4
                c=counts[n,t//S]
                A,P=compare(x,a,u)
                assert compare(x+x[-1:],a,u)==(A,P)
                A0,P0=compare(x,a,0)
                assert A0==P0
                vals=[compare(x[:i]+x[i+1:],a,u) for i in range(n)]
                assert all(y<=A and z<=P for y,z in vals)
                c['layouts']+=1
                c['full']+=int(A==C)
                c['contacts']+=int(t in g)
                c['deletions']+=n
                if not fresh:
                    continue
                c['representatives']+=1
                c['orders']+=len(ranks)
                # Vectorized perturbed G from gap identity checked above.
                def score(b):
                    v=np.roll(b,-1,axis=1)-b
                    v[:,-1]+=C
                    return np.where(v<=t,np.maximum(0,v-(t-2*u)),0).sum(1)
                b=ranks+np.array(x)
                pre=score(b)
                jumps=np.rint((A-P-pre)/(2*u)).astype(int)
                assert Counter(jumps)==law(g,t)
                for i,(after,fixed) in enumerate(vals):
                    post=score(np.delete(b,i,axis=1))
                    shift=(after-fixed-(A-P))-(post-pre)
                    assert Counter(np.rint(shift/(2*u)).astype(int))==change(g,t,i)
                    c['paired_orders']+=len(ranks)
    fields='layouts full contacts deletions representatives orders paired_orders'.split()
    with open('synthetic.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['n','threshold',*fields])
        for key,c in counts.items():
            writer.writerow([*key,*[c[z] for z in fields]])
    print('all checks passed',sum(counts.values(),Counter()))


if __name__=='__main__':
    main()
