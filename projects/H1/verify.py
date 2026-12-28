"""Check common readiness against individual choices. Departure indices start at zero."""
import csv,gzip,io
from collections import Counter
from itertools import combinations_with_replacement,product,accumulate
from functools import cache

@cache
def counts(n,d):
    if d==1:
        return ((n,),)
    return tuple((x,)+y for x in range(n+1) for y in counts(n-x,d-1))

def choices(groups,d,shared):
    options=[]
    for l,u,n in groups:
        options.append([(0,)*l+a+(0,)*(d-1-u)
                        for a in counts(n,u-l+1) if not shared or max(a)==n])
    return {tuple(map(sum,zip(*z))) for z in product(*options)}

def costs(r,b):
    q=free=fifo=0
    for z,h in zip(r,b):
        free+=max(z-h,0)
        fifo+=min(h,q)
        q+=z-h
        if q<0:return None
    assert q==0
    return free,fifo

@cache
def checked(r,b):
    """Enumerate all ready-time sequences in boarding order, including ties."""
    seats=[j for j,m in enumerate(b) for _ in range(m)]
    left=list(r)
    def boarding(t,last,ordered,missed):
        if t==len(seats):
            yield missed,ordered
            return
        for j in range(seats[t]+1):
            if left[j]:
                left[j]-=1
                yield from boarding(t+1,j,ordered and j>=last,missed+(j!=seats[t]))
                left[j]+=1
    actual=list(boarding(0,-1,True,0))
    measured=None if not actual else (min(m for m,_ in actual),min(m for m,f in actual if f))
    assert measured==costs(r,b)
    return measured

def rounded(groups,target):
    """Schedule whole cohorts while meeting cumulative target."""
    unscheduled=set(range(len(groups)))
    a=[0]*len(target)
    done=0
    for j,t in enumerate(accumulate(target)):
        for i in sorted(unscheduled,key=lambda i:(groups[i][1],i)):
            l,u,n=groups[i]
            assert u>=j
            if l<=j and (u==j or done<t):
                done+=n
                a[j]+=n
                unscheduled.remove(i)
    assert not unscheduled
    return tuple(a)

def local(groups,d):
    weights=[max((n-1 for l,u,n in groups if l<=j<u),default=0) for j in range(d)]
    x=y=0
    for w in weights:
        x,y=y,max(y,x+w)
    return weights,y

def best(rs,b,f):
    pairs=[z for r in rs if (z:=f(r,b)) is not None]
    return tuple(map(min,zip(*pairs))) if pairs else None

def main():
    stats=Counter()
    mx={}
    with gzip.GzipFile("raw.csv.gz","wb",mtime=0) as z,io.TextIOWrapper(z) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow("d groups B individual_free individual_fifo shared_free shared_fifo local".split())
        for d in (2,3,4):
            gs=[(l,u,n) for l in range(d) for u in range(l,d) for n in range(1,4)]
            for g in (1,2,3):
                for groups in combinations_with_replacement(gs,g):
                    total=sum(n for l,u,n in groups)
                    if total>6:continue
                    m=max(n for l,u,n in groups)
                    free=d//2*(m-1)
                    fifo=(d-1)*(m-1)
                    small=choices(groups,d,False)
                    big=choices(groups,d,True)
                    weights,tight=local(groups,d)
                    assert tight<=free and big<=small
                    for r in small:
                        p=rounded(groups,r)
                        assert p in big
                        assert all(0<=a-b<=c for a,b,c in zip(accumulate(p),accumulate(r),weights))
                        stats['rounded profiles']+=1
                    group_string=' '.join(f'{l+1}-{u+1}:{n}' for l,u,n in groups)
                    for b in counts(total,d):
                        stats['instances']+=1
                        x=best(small,b,checked)
                        y=best(big,b,checked)
                        assert bool(x)==bool(y)
                        out.writerow([d,group_string,' '.join(map(str,b)),*(x or ['','']),*(y or ['','']),tight])
                        if x is None:continue
                        stats['feasible']+=1
                        a,c=y[0]-x[0],y[1]-x[1]
                        assert 0<=a<=tight and 0<=c<=fifo
                        assert x[0]<=x[1] and y[0]<=y[1]
                        stats['strict free']+=a>0
                        stats['strict fifo']+=c>0
                        stats['shared rule changes']+=y[0]!=y[1]
                        stats['local improves']+=tight<free
                        old=mx.get((d,m),(0,0))
                        mx[d,m]=max(a,old[0]),max(c,old[1])
    print(dict(stats))
    print('maxima (d,M) -> (free,FIFO)',sorted(mx.items()))
    print('distinct boarding checks',checked.cache_info().currsize)
    assert min(stats[k] for k in ('strict free','strict fifo','shared rule changes','local improves'))>0
    with open('families.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('d M family shared_free shared_fifo'.split())
        for d,m in product(range(2,8),range(2,5)):
            for rule in (0,1):
                firsts=range(0,d-1,1 if rule else 2)
                groups=[(i,i+1,m) for i in firsts]
                b=[0]*d
                for i in firsts:
                    b[i]+=1
                    b[i+1]+=m-1
                assert costs(b,b)==(0,0)
                pair=best(choices(groups,d,True),b,costs)
                assert pair[rule]==len(groups)*(m-1)
                out.writerow([d,m,'fifo' if rule else 'free',*pair])
    print('36 equality controls passed')

if __name__=='__main__':
    main()
