"""A3 prospective extension. Exact endpoint, integer-grid and limit checks."""
from fractions import Fraction as F
from math import sqrt
from collections import defaultdict
import csv
from search import ROOT, search, worlds
from audit import release

R = F(23*177,21*179)
C = (R-1/R)/2
MODES = ('exclude','up','even')

def save(name,columns,rows):
    with (ROOT/name).open('w') as fp:
        writer=csv.writer(fp,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)

def code(x,n,mode):
    j,rem=divmod(x*100,n)
    if rem*2==n:
        if mode=='exclude':
            return None
        return j+(mode=='up' or j%2)
    return j+(rem*2>n)

def endpoints():
    rows=[]
    for mode in MODES:
        for j in range(101):
            a,b=max(20,2*j-1),min(180,2*j+1)
            if a>b:
                rows.append([mode,j,'','','','',''])
                continue
            inside=[a,b]+([100] if a<=100<=b else [])
            z=[x*(200-x) for x in inside]
            ratio=F(max(z),min(z))
            rows.append([mode,j,a,b,int(code(a,200,mode)==j),int(code(b,200,mode)==j),ratio])
        winners=[r[1] for r in rows if r[0]==mode and r[-1]==R]
        assert winners==[11,89] and max(r[-1] for r in rows if r[-1])==R
    save('cells.csv','rule percent low_200 high_200 low_inc high_inc ratio_sup',rows)

def discrete():
    rows=[]
    for mode in MODES:
        start=len(rows)
        for n in range(1,1001):
            by=defaultdict(list)
            for x in range((n+9)//10,9*n//10+1):
                j=code(x,n,mode)
                if j is not None:
                    by[j].append(x*(n-x))
            best=max((F(max(v),min(v)) for v in by.values()),default=None)
            assert best is None or best<R
            rows.append([mode,n,best])
        print(mode,max((x[2],x[1]) for x in rows[start:] if x[2]))
    save('integer-cells.csv','rule n max_ratio',rows)

def evaluate(studies):
    weights=[]
    diff=[]
    for n,a,b in studies:
        assert n<=10*a<=9*n and n<=10*b<=9*n
        weights.append(F(n**3,a*(n-a)+b*(n-b)))
        diff.append(F(a-b,n))
    W=sum(weights)
    T=sum(d*w for d,w in zip(diff,weights))/W
    Q=sum(w*(d-T)**2 for w,d in zip(weights,diff))
    z=T*T*W/Q
    return T,W,Q,z

def examples():
    rows=[]
    for scaled in (False,True):
        for m in range(3,10):
            N=10**m
            M=int(R*N-40)
            t=[]
            ls=[]
            for world in (0,1):
                studies=[]
                for i,p in enumerate((M,N)):
                    n=p*N if scaled else p
                    delta=p if scaled else 1
                    x=21*n//200+1 if world==i else (23*n-1)//200-delta
                    a,b=(x,x+delta) if i else (x+delta,x)
                    studies.append((n,a,b))
                ls.append([(n,code(a,n,'exclude'),code(b,n,'exclude'),a-b) for n,a,b in studies])
                T,W,Q,z=evaluate(studies)
                t.append((T,z))
                rows.append([int(scaled),m,world,*studies[0],*studies[1],T,W,Q,z])
            assert ls[0]==ls[1] and all(a==b==11 for _,a,b,_ in ls[0])
            reverse=t[0][0]*t[1][0]<0
            ratio=max(x[1] for x in t)/C**2
            if reverse:
                assert ratio<1
            print('equal_d',scaled,m,'reversed',reverse,'fraction',sqrt(ratio))
            if scaled and m==9:
                assert reverse and ratio>F(999,1000)**2
    save('bound.csv','equal_magnitude m world n1 a1 b1 n2 a2 b2 T W Q T2W_over_Q',rows)

def original():
    for n,i in [(105,3),(114,4),(123,5)]:
        row=search(n)[i]
        spec=row if i==3 else row[1]
        for data in worlds(spec):
            _,T,_=release(n,data)
            value,W,Q,z=evaluate([(n,a,b) for a,b in data])
            assert T==value and z<C*C
        print(n,'T sqrt(W/Q) absolute',sqrt(z))

if __name__=='__main__':
    endpoints()
    discrete()
    examples()
    original()
    print('R,c,crude c',R,C,float(C),float((F(979,900)-F(900,979))/2))
    print('Q threshold and k cutoff',float((F(49,25)/C)**2),int((F(49,25)/C)**2)+1)
