"""Exact comparative lags and numerical checks for the selected masks."""
import csv
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import log,sqrt
import numpy as np

L=range(-8,9)
Z=[F(p,q) for p,q in [(1,2),(3,4),(4,5),(9,10),(19,20),(39,40)]]
B=[[[z.numerator**((j-k)**2)*z.denominator**(256-(j-k)**2) for j in L] for k in L] for z in Z]

def exact(w):
    return [[sum(v*x for v,x in zip(w,r)) for r in b] for b in B]

def get(s):
    top=max(s)
    i=s.index(top)
    return i-8,F(top-max(s[:i]+s[i+1:]),top)

def rank(results):
    pairs=[(min(d,e),-a,-b) for (a,(k,d)),(b,(j,e)) in combinations(enumerate(results),2)
           if k*j<0 and d and e]
    m,a,b=max(pairs,default=(F(0),0,0))
    return m,-a,-b

def measure(w):
    return sum(w),sum(k*x for k,x in zip(L,w)),int(w[8]>0),int(w==w[::-1])

def logrow(key,w,r,m,a,b):
    return [key,*measure(w),' '.join(str(k) if d else 'tie' for k,d in r),
            ' '.join(f'{float(d):.9g}' for k,d in r),float(m),str(Z[a]) if m else '',str(Z[b]) if m else '']

def report(name,count,rows):
    with open(name+'.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['id','n','moment','center','symmetric','lags','margins','best_margin','z1','z2'])
        writer.writerows(rows)
    for key,v in sorted(count.items()):print(key,*v)

def add(count,key,m):
    c=count.setdefault(key,[0]*4)
    c[0]+=1
    c[1]+=int(bool(m))
    c[2]+=int(m>=F(1,200))
    c[3]+=int(m>=F(1,100))

def bits(i):return [(i>>j)&1 for j in range(17)]

def bound(w,z,k):
    # Exact interval geometry, float64 kernel evaluations
    w=np.array(w,dtype=float)/sum(w)
    j=np.array(list(L))*np.sign(k)
    for n in (512,1024,2048,4096,8192):
        x=np.arange(0,8*n+1)[:,None]/n
        right=((float(z)**((x-j)**2))*w).sum(axis=1)
        d=np.maximum(0,np.maximum(-x[1:]-j,j+x[:-1]))
        upper=((float(z)**(d**2))*w).sum(axis=1).max()
        if abs(right.max()-upper)>1e-10:
            return n,right.argmax()/n*np.sign(k),right.max(),upper,right.max()-upper
    return n,right.argmax()/n*np.sign(k),right.max(),upper,right.max()-upper

def binary():
    left=[exact(bits(i)) for i in range(256)]
    right=[exact(bits(i<<8)) for i in range(512)]
    count={}
    rows=[]
    selected=[]
    for i in range(1<<17):
        if i.bit_count()<5:continue
        w=bits(i)
        _,t,c,s=measure(w)
        r=[get([x+y for x,y in zip(l,h)]) for l,h in zip(left[i%256],right[i//256])]
        m,a,b=rank(r)
        if s:assert not m
        for key,inc in [('all',True),('center',c),('zero',not t),
                        ('primary',c and not t),('primary_sym',c and not t and s)]:
            if inc:add(count,key,m)
        if not t and c:
            rows.append(logrow(i,w,r,m,a,b))
            if m>=F(1,200):
                for u,v in combinations(range(len(Z)),2):
                    mm=min(r[u][1],r[v][1])
                    if r[u][0]*r[v][0]<0 and mm>=F(1,200):selected.append((-mm,i,u,v))
    report('primary',count,rows)
    for neg,i,a,b in sorted(selected):
        w=bits(i)
        r=list(map(get,exact(w)))
        print('candidate',i,w,float(-neg))
        ok=True
        for u in (a,b):
            k,d=r[u]
            assert get(exact(w[::-1])[u])==(-k,d)
            result=bound(w,Z[u],k)
            print(Z[u],sqrt(-1/(4*log(float(Z[u])))),k,float(d),*result)
            ok &= result[-1]>1e-10
        if ok:break
    else:print('no validated primary case')

def observed():
    count={}
    rows=[]
    with open('masks.csv') as f:
        for entry in csv.DictReader(f):
            data=list(map(int,entry['rows']))
            assert len(data)==153
            w=[sum(data[i::17]) for i in range(17)]
            year=entry['time'][:4]
            site=entry['basin']+'-'+year
            key=entry['basin']+'-'+entry['time']
            count[site+'_retrieved']=count.get(site+'_retrieved',[0])
            count[site+'_retrieved'][0]+=1
            if sum(w)<17 or sum(bool(x) for x in w)<5:continue
            r=list(map(get,exact(w)))
            m,a,b=rank(r)
            if m:
                rm=list(map(get,exact(w[::-1])))
                assert all((not d or k==-j) and d==e for (k,d),(j,e) in zip(r,rm))
            rows.append(logrow(key,w,r,m,a,b))
            t=measure(w)[1]
            for grp in [site,year,site+'_centerPixel'+str(data[76]),site+'_centerColumn'+str(int(w[8]>0)),
                        site+'_centroid'+('0' if not t else '+' if t>0 else '-')]:
                add(count,grp,m)
    report('stress',count,rows)

if __name__=='__main__':
    print('eligible, unique reversal, 0.5%, 1% (retrieved rows give raw count only)')
    binary()
    observed()
