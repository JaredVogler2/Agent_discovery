import csv,gzip
from itertools import product
from fractions import Fraction as F
from enumerate_traces import design,pairs
from capacity import continuous
from check_continuous import designs,eff
from fast import fast,continuous_fast


def as_tuple(s):
    return tuple(map(int,s.split()))


def regression():
    with gzip.open('raw.csv.gz','rt') as f:
        cases={(as_tuple(r['lengths']),as_tuple(r['A']),int(r['a']),int(r['b'])):
               int(r['range']) for r in csv.DictReader(f)}
    count=0
    for ns in design:
        for A in product(*(range(-n,n+1) for n in ns)):
            for a,b in pairs:
                got=fast(A,[max(0,x) for x in A],[(x+t)//2 for x,t in zip(A,ns)],a,b,True)
                assert got==cases.pop((ns,A,a,b),None)
                count+=1
    assert not cases and count==23296
    print('Integer labels checked',count)
    count=0
    with open('continuous.csv') as f:
        for row in csv.DictReader(f):
            T,C,D=designs[int(row['design'])-1]
            got=continuous_fast(T,as_tuple(row['A']),C,D,F(row['a']),F(row['b']))
            ref=row['vertex_range']
            assert got==(F(ref) if ref else None)
            count+=1
    assert count==5058
    print('Continuous labels checked',count)


def fresh():
    count=0
    err=0
    highs={}
    with open('fractional.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['n','z','a','b','quadratic','fast'])
        for n,z,(a,b) in product((1,2,3,7,16,31,64,127,256),range(5),eff):
            U=[(i*i+3*z+i*z)%11 for i in range(n)]
            T,A,C,D=[],[],[],[]
            for i in range(n):
                v=(a/b)*U[(i+1)%n]
                c,d=1+(2*i+z)%5,1+(i+3*z)%7
                C.append(c)
                D.append(d)
                A.append(U[i]-v)
                T.append(F(U[i],c)+v/d+F((i+z)%3,4)+F(1,17))
            got=continuous_fast(T,A,C,D,a,b)
            ref=continuous(T,A,C,D,a,b)
            assert got is not None and ref is not None
            highs[a,b]=max(highs.get((a,b),0),got)
            err=max(err,abs(got-ref))
            writer.writerow([n,z,a,b,ref,got])
            count+=1
    print('Fresh cases',count,'maximum error',err)
    print('Maxima',highs)
    assert count==135 and err==0 and min(highs.values())>0


if __name__=='__main__':
    regression()
    fresh()
