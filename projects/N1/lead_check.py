"""Lead check from N1 protocol, without importing any primary scripts."""
from functools import cache
from itertools import product
from collections import Counter
from math import pi,sin,cos,hypot
from random import Random
import csv

@cache
def ranks(n):
    # Quarter-sector units. Fold the distance around the ring.
    orders=set()
    for angle in range(1,4*n,2):
        dist=[abs((4*i-angle+2*n)%(4*n)-2*n) for i in range(n)]
        assert len(set(dist))==n
        orders.add(tuple(sorted(range(n),key=dist.__getitem__)))
    assert len(orders)==2*n
    return sorted(orders)

def minimum(measured,width):
    n=len(measured)
    covers=set()
    for order in ranks(n):
        # Earliest admissible monotone arrival at each rank equals
        # largest lower limit seen so far, including the receiver.
        latest=-float('inf')
        hits=0
        for i in order:
            latest=max(latest,measured[i]-width)
            if latest<=measured[i]+width:hits|=1<<i
        covers.add(hits)
    full=(1<<n)-1
    if full in covers:return 1
    candidates=[]
    for bits in sorted(covers,key=int.bit_count,reverse=True):
        if all(bits&b!=bits for b in candidates):candidates.append(bits)
    @cache
    def best(unmet):
        if not unmet:return 0
        pivot=unmet&-unmet
        return 1+min(best(unmet&~b) for b in candidates if b&pivot)
    return best(full)

def runs(m,w):
    result=1
    for u in set(m):
        labels=[v<=u for v in m if v<=u or v>u+2*w]
        result=max(result,sum(a and not b for a,b in zip(labels,labels[1:]+labels[:1])))
    return result
def arrivals(phi,axis,angle,lag,offset,noise,stress):
    origins=[(phi,0)]
    if angle:origins.append((phi+angle*pi/180,lag))
    def time(i,b,t):
        dx=150*cos(i*pi/12)-90*cos(b)
        dy=150*sin(i*pi/12)-90*sin(b)
        if stress:
            dx,dy=1.1*(dx*cos(axis)+dy*sin(axis)),.9*(dy*cos(axis)-dx*sin(axis))
        return t+5*hypot(dx,dy)
    return [offset+round(err+min(time(i,*src) for src in origins))
            for i,err in enumerate(noise)]

def main():
    rng=Random(7802026)
    for w in [0,.5]:
        tally=Counter((minimum(row,w),runs(row,w)) for row in product(range(4),repeat=6))
        print(w,sorted(tally.items()))
    totals=Counter()
    with open('lead_counts.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['angle','delay','stress','width','n','multiple','excess','runs','max_sources'])
        for angle,lag in [(0,0),*product(range(30,181,30),range(0,361,120))]:
            n=250 if angle else 1000
            groups=[(False,20),(True,20),(True,140)]
            count={k:Counter() for k in groups}
            for _ in range(n):
                phi,axis=[rng.random()*2*pi for _ in range(2)]
                offset=rng.randint(-600,600)
                noise=[rng.uniform(-19.5,19.5) for _ in range(24)]
                for stress,w in groups:
                    obs=arrivals(phi,axis,angle,lag,offset,noise,stress)
                    if w==20:
                        assert raw.pop((angle,lag,stress,offset,round(phi,9)))==obs
                    r=minimum(obs,w)
                    lower=runs(obs,w)
                    assert lower<=r
                    count[stress,w][r,lower]+=1
            for k,table in count.items():
                m=sum(v for (r,b),v in table.items() if r>1)
                e=sum(v for (r,b),v in table.items() if r>1+bool(angle))
                b=sum(v for (r,b),v in table.items() if b>1)
                out.writerow([angle,lag,*k,n,m,e,b,max(table)[0]])
                totals[k,bool(angle),'multiple']+=m
                totals[k,bool(angle),'excess']+=e
                totals[k,bool(angle),'runs']+=b
                if k==(False,20) and angle>=120 and lag<=240:totals['primary']+=m
    assert not raw
    for k,v in totals.items():print(k,v)

if __name__=='__main__':
    raw={(int(v['separation']),int(v['delay']),int(v['anisotropic']),int(v['shift']),round(float(v['bearing']),9)):
         list(map(int,v['seconds'].split())) for v in csv.DictReader(open('raw.csv'))}
    assert len(raw)==14000
    main()
