"""Common roots of families of rational quadratics without numerical tolerances."""
from math import gcd,isqrt,lcm
from itertools import combinations,product
from collections import defaultdict
from fractions import Fraction as F
import csv
import numpy as np
from reduced import kernel,reduced
from cycles import families

def roots(polys):
    polys=[(int(a),int(b),int(c)) for a,b,c in polys if a or b or c]
    assert polys
    def linear(u,v):
        if not u:return set()
        x=F(-v,u)
        return {x} if x>0 and all(a*x*x+b*x+c==0 for a,b,c in polys) else set()
    a,b,c=polys[0]
    if not a:return linear(b,c)
    for d,e,f in polys[1:]:
        u,v=a*e-b*d,a*f-c*d
        if u or v:return linear(u,v)
    g=gcd(a,b,c)*(1 if a>0 else -1)
    a,b,c=a//g,b//g,c//g
    delta=b*b-4*a*c
    if delta<0:return set()
    z=isqrt(delta)
    if z*z==delta:
        return {F(-b+t,2*a) for t in [z,-z] if t>b}
    out=set()
    if b<0 or delta>b*b:out.add((a,b,c,1))
    if b<0 and b*b>delta:out.add((a,b,c,-1))
    return out

def tests():
    assert roots([(0,0,0),(1,0,-2),(-2,0,4)])=={(1,0,-2,1)}
    assert roots([(1,-4,4)])=={2}
    assert roots([(1,-2,0)])=={2}
    assert roots([(1,0,0)])==set()
    assert roots([(1,1,1)])==set()
    assert roots([(1,-3,2),(1,-4,3)])=={1}
    assert roots([(1,-3,2),(0,1,3)])==set()
    assert roots([(1,-4,2)])=={(1,-4,2,1),(1,-4,2,-1)}
    assert roots([(0,1,0),(0,0,1)])==set()

def direct3(flags,rows):
    values=[]
    for _,own,cross,words in families(flags,'1100',rows):
        m=len(cross)
        M,den=kernel(m,3)
        b=np.array(list(map(int,cross)))
        Z=np.eye(3,dtype=np.int64)[b+np.roll(b,-1)]
        D=np.diff(np.array([list(map(int,w+w[:1])) for w in words]),axis=1)
        W=Z[None,:,:]*D[:,:,None]
        total=np.einsum('rij,ik,rkl,r->jl',W,M,W,[1+int(bit) for bit in own])
        values.append(total[np.triu_indices(3)])
    return np.array(values)

def factor(m,k):
    return (1+k) if m==4 else (2+k)*(2+3*k)

def coefficients(key,flags,rows):
    M=np.frombuffer(key,dtype=np.int64).reshape(2,21)
    f=[M[:,3+6*k:9+6*k].copy() for k in range(3)]+[direct3(flags,rows)]
    for j,m in enumerate((4,6)):
        D=lcm(*(kernel(m,k)[1] for k in range(4)))
        assert D<1000000
        for k in range(4):
            f[k][j]*=(D//kernel(m,k)[1])*factor(m,k)
    a=f[2]-2*f[1]+f[0]
    b=2*(f[1]-f[0])-a
    c=2*f[0]
    assert not a[0].any()
    assert np.array_equal(9*a+3*b+c,2*f[3])
    return np.stack((a,b,c),axis=2).reshape(-1,3)

if __name__=='__main__':
    tests()
    words=[''.join(x) for x in product('01',repeat=4) if x.count('1')==2]
    cells=[u for u in product(words,repeat=6) if all(col.count('1')==3 for col in zip(*u))]
    assert len(cells)==1860
    exceptional=defaultdict(list)
    n=pairs=zero=zero_pairs=0
    with open('positive.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['layout','all','pairs','zero','zero_pairs','positive_pairs'])
        for mask in product('01',repeat=6):
            r=''.join(mask)
            groups=defaultdict(dict)
            for rows in cells:
                key=reduced(r,rows)
                groups[key[0]].setdefault(key[3],rows)
            local=np.zeros(5,dtype=np.int64)
            for group in groups.values():
                polys=[coefficients(k,r,row) for k,row in group.items()]
                labels=[''.join(row) for row in group.values()]
                local[0]+=len(polys)
                local[2]+=len({P[:,2].tobytes() for P in polys})
                for i,j in combinations(range(len(polys)),2):
                    D=polys[i]-polys[j]
                    sol=roots(D)
                    local[1]+=1
                    local[3]+=int(not D[:,2].any())
                    local[4]+=int(bool(sol))
                    for value in sol:
                        exceptional[value].append((r,labels[i],labels[j]))
            wr.writerow([r,*local])
            n+=local[0];pairs+=local[1];zero+=local[2];zero_pairs+=local[3]
    assert (n,zero)==(18852,18828)
    print('all classes',n,'tested pairs',pairs,'zero classes',zero,'zero pairs',zero_pairs)
    print('positive exceptional values',len(exceptional))
    for v,events in exceptional.items():
        merges={}
        def rep(x):
            while x in merges:x=merges[x]
            return x
        for r,x,y in events:
            i,j=rep((r,x)),rep((r,y))
            if i!=j:merges[i]=j
        print('root',v,'classes',n-len(merges),'pairs',len(events),'example',events[0])
