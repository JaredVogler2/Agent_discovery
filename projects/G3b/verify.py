"""Verify exhaustive representatives, construction, and small unrestricted circles."""
from math import gcd
from fractions import Fraction
from itertools import accumulate
import csv

def ceildiv(x,y):
    return (x+y-1)//y


def bounds(h,k):
    lower,r=max((h*(k+1-i-ceildiv(k,i)),i) for i in range(1,k+1))
    upper=max(h*(k+1-i)-ceildiv(h*k,i) for i in range(1,k+1))
    return lower,upper,r


def complementary(k,r):
    base=[]
    for i in range(r):
        base.extend([1]*(k//r+(i<k%r)))
        base.extend([0]*(k-r+1 if i==0 else 1))
    return [[i for i,x in enumerate(base) if x==bit] for bit in [1,0]]


def gaps(sites,N):
    return [b-a for a,b in zip(sites,sites[1:]+[sites[0]+N])]


def direct(sites,N):
    v=[0]*N
    for a in sites:
        for b in sites:
            v[(b-a)%N]+=1
    return v


def certify(first,second,N,h,limit):
    assert len(first)==len(second)>0
    for x in [first,second]:
        assert sorted(set(x))==x and x[0]>=0 and x[-1]<N and min(gaps(x,N))>=h
    assert direct(first,N)[:limit]==direct(second,N)[:limit]
    return max(gaps(first,N))-max(gaps(second,N))


def binary_check(summaries):
    tested=overlap=0
    peak=Fraction(0)
    with open('binary.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('N patterns signatures contrast'.split())
        for N in range(3,17):
            limit=(1<<N)-1
            table={}
            for mask in range(1,limit):
                tested+=1
                sig=tuple((mask & ((mask<<i)|(mask>>(N-i)))).bit_count() for i in range(N))
                z=[i for i in range(N) if mask>>i & 1]
                gap=gaps(z,N)
                shortest,longest=min(gap),max(gap)
                if sig not in table:
                    table[sig]=(shortest,longest,longest)
                else:
                    h,lo,hi=table[sig]
                    assert h==shortest
                    table[sig]=h,min(lo,longest),max(hi,longest)
            D=max(hi-lo for _,lo,hi in table.values())
            w.writerow([N,limit-1,len(table),D])
            assert 2*D<N
            peak=max(peak,Fraction(D,N))
            for (h,k),reference in summaries.items():
                if 2*h*k==N:
                    observed=max(hi-lo for sig,(g,lo,hi) in table.items() if sig[0]==k and g>=h)
                    assert observed==reference
                    overlap+=1
    print('Binary sets',tested,'cross-checks',overlap,'max normalized',peak)


def constructions():
    rows=0
    with open('motifs.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('h s N particles g1 g2 normalized'.split())
        for h in range(1,6):
            for s in range(2,13):
                k=s*s
                width=2*h+1
                N=2*k*width
                x,y=[[width*i+j for i in sites for j in (0,h)] for sites in complementary(k,s)]
                D=certify(x,y,N,h,N)
                assert D>0 and 2*len(x)!=N and Fraction(D,N)==Fraction((s-1)**2,2*s*s)
                for z in [x,y]:
                    assert gcd(N,*(a-z[0] for a in z))==1
                w.writerow([h,s,N,len(x),max(gaps(x,N)),max(gaps(y,N)),Fraction(D,N)])
                rows+=1
    print('Motif checks',rows)


if __name__=='__main__':
    summaries={}
    strict=ambiguous=orbits=positive=short_gain=0
    exceptions=[]
    for row in csv.DictReader(open('raw.csv')):
        h,k,N,D,S=[int(row[x]) for x in ['h','k','N','maximum','short_maximum']]
        assert N==2*h*k and (h,k) not in summaries
        summaries[h,k]=D
        orbits+=int(row['orbits'])
        positive+=int(row['positive'])
        for prefix in ['','short_']:
            words=[list(map(int,row[prefix+key+'_gaps'].split())) for key in ['large','small']]
            assert all(len(w)==k and sum(w)==N for w in words)
            x,y=[list(accumulate(w[:-1],initial=0)) for w in words]
            assert certify(x,y,N,h,2*h if prefix else N)==(S if prefix else D)
        L,U,r=bounds(h,k)
        x,y=[[h*j for j in z] for z in complementary(k,r)]
        assert certify(x,y,N,h,N)==L
        assert L<=D<=S==U and 2*D<N
        strict+=U < N-(k-1)*h-ceildiv(N,k)
        ambiguous+=L<U
        short_gain+=D<S
        if D>L:
            exceptions.append(row)
    assert set(summaries)=={(h,k) for h in range(1,5) for k in range(2,12-h)}
    assert strict>0
    print('Designs',len(summaries),'orbits',orbits,'positive classes',positive)
    print('Strict baseline improvements',strict,'open bounds',ambiguous,'short exceeds full',short_gain)
    print('Stronger conjecture failures',len(exceptions),exceptions[:1])
    binary_check(summaries)
    constructions()
