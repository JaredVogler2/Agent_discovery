"""Independent J1 implementation using deficits of intervals of neighboring bins."""
import csv,math,random
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import product

def mode(c):
    return min(c,key=lambda i:(-c[i],i))

def support(f,b):
    # b[j] records can go to j or j+1.
    start=min([*f,*b])
    end=max([*f,*(i+1 for i in b)])
    answer=set()
    for j in range(start,end+1):
        peak=f[j]+b[j-1]+b[j]
        if peak==0:continue
        # Maximum deficit of a contiguous block ending at i after fixing j.
        worst=0
        for i in range(start,end+1):
            if i==j:
                worst=0
                continue
            load=f[i]-peak+int(i<j)
            if i in (start,j+1):
                worst=load
            else:
                worst=load+max(0,worst+b[i-1])
            if worst>0:break
        else:answer.add(j)
    return answer

def split(r):
    f,b=Counter(),Counter()
    for z,n in r.items():
        i,j=divmod(z,10)
        if j==5:b[i]+=n
        else:f[i+(j>5)]+=n
    return f,b

def finite():
    miss=noncontig=0
    for v in product(range(3),repeat=9):
        if not any(v):continue
        f=Counter(dict(enumerate(v[:5])))
        b=Counter(dict(enumerate(v[5:])))
        modes=set()
        for a in product(*(range(x+1) for x in v[5:])):
            x=list(v[:5])
            for j,n in enumerate(a):
                x[j]+=n
                x[j+1]+=v[j+5]-n
            modes.add(x.index(max(x)))
        assert modes==support(f,b)
        miss+=bool(modes-{mode(f+b),mode(f+Counter({i+1:n for i,n in b.items()}))})
        noncontig+=max(modes)-min(modes)+1>len(modes)
    print("finite",miss,noncontig,flush=True)

def field(ml):
    rows=defaultdict(list)
    for r in csv.DictReader(open('inputs/events.csv')):
        key=r['sequence'],int(r['week'])
        if r['decision']=='ok' and (not ml or r['magType'].lower()=='ml'):
            rows[key].append(Fraction(r['mag']))
    def get(vals):
        r=Counter((100*x+Fraction(1,2))//1 for x in vals)
        f,b=split(r)
        def direct(which):
            c=Counter()
            for x in vals:
                i,left=divmod(10*x,1)
                c[i+(left>Fraction(1,2) or (left==Fraction(1,2) and which(i)))]+=1
            return mode(c)
        labels=[direct(lambda i:True),direct(lambda i:False),direct(lambda i:i%2==1),
                mode(f+b),mode(f+Counter({i+1:n for i,n in b.items()}))]
        return labels,support(f,b)
    for s in ('El Mayor','Napa','Ridgecrest','Antelope','Ferndale','Mendocino'):
        a,b=rows[s,1],rows[s,2]
        if min(len(a),len(b))<30:
            print(ml,s,len(a),len(b),'excluded')
            continue
        left,l=get(a)
        right,r=get(b)
        diff=[i-j for i,j in zip(left,right)]
        possible={i-j for i in l for j in r}
        assert diff[0] in possible
        print(ml,s,len(a),len(b),diff,sorted(l),sorted(r),sorted(possible),flush=True)

def mc():
    rnd=random.Random(20261228).random
    changes=Counter()
    for _ in range(2000):
        f=Counter()
        r=Counter()
        accepted=0
        while accepted<1000:
            x=-math.log10(1-rnd())
            if rnd()>=1/(1+math.exp((1-x)/.15)):continue
            accepted+=1
            f[math.floor(10*x+.5)]+=1
            r[math.floor(100*x+.5)]+=1
        exact=mode(f)
        fixed,edges=split(r)
        assert exact in support(fixed,edges)
        second=mode(fixed+Counter({i+1:n for i,n in edges.items()}))
        changes[second-exact]+=1
    print('simulation',changes,sum(k*v for k,v in changes.items())/20000)
    return 2000-changes[0]

field(False)
field(True)
finite()
shifted=mc()
n=2000
z=1.959963984540054
p=shifted/n
center=(p+z*z/(2*n))/(1+z*z/n)
radius=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
print('Wilson limits',center-radius,center+radius)
