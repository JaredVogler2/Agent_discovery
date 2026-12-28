"""Independent sign audit with rational Taylor enclosures of cosine."""
from fractions import Fraction as Q
from functools import cache
from math import factorial
from collections import Counter,defaultdict
import csv,gzip

@cache
def kernel(step,k):
    # Coordinates are integer multiples of 1/3. Bound k²(1-cos(step/(3k))).
    x=Q(step,3*k)
    assert 0<=x<=5
    lower=sum((-1)**(i+1)*x**(2*i)/factorial(2*i) for i in range(1,17))
    return lower*k*k,(lower+x**34/factorial(34))*k*k

@cache
def summary(items,k):
    n=sum(v for i,v in items)
    assert sum(i*v for i,v in items)==0
    variance=Q(sum(i*i*v for i,v in items),9*n)
    gaps=Counter()
    for i,v in items:
        for j,w in items:
            if i<j:gaps[j-i]+=2*v*w
    lower,upper=[sum(kernel(d,k)[p]*count for d,count in gaps.items())/n**2
                 for p in (0,1)]
    f=1-Q((items[-1][0]-items[0][0])**2,108*k*k)
    assert lower<=variance and f*variance<=upper
    return variance,lower,upper,f

def contrast(x,y,z):
    return (12*y-7*x-5*z)/108

def labels(data,k,L):
    a,b,c=[summary(data[i],k) for i in (2,3,4)]
    value=contrast(a[0],b[0],c[0])
    radius=Q(L,9)
    exact=int(value>radius)-int(value<-radius)
    if min(a[3],b[3],c[3])<=0:return exact,0
    low=contrast(a[2]/a[3],b[1],c[2]/c[3])-radius
    high=contrast(a[1],b[2]/b[3],c[1])+radius
    guard=Q(1,10**9)
    sign=int(low>guard)-int(high<-guard)
    assert not sign or sign==exact
    return exact,sign

profiles=defaultdict(dict)
with gzip.open('profiles.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        p=list(map(int,r['numerators'].split()))
        assert min(p)>=0 and sum(p)==int(r['denominator'])
        profiles[r['id']][int(r['q'])]=tuple((int(r['first'])+i,v) for i,v in enumerate(p) if v)

for prefix,peaks in [('sharp',range(1,6)),('two',[1,2,3,5])]:
    for i in peaks:
        assert profiles[prefix+'0'][i]==profiles[prefix+'1'][i]

with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['id','k','L','moment','fourier'])
    for k in [64,32,16]:
        for L in [1,2]:
            counts=Counter()
            for key,data in profiles.items():
                a,b=labels(data,k,L)
                out.writerow([key,k,L,a,b])
                if key.isdigit():counts[a,b]+=1
            print(k,L,sorted(counts.items()))
