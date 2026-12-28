"""Integer ground truth by enumerating every compatible vector."""
from functools import lru_cache
from itertools import product,combinations_with_replacement
import csv,gzip,io
from collections import Counter
from reach import grid,walk,certify,propagate,tighten

PATH=(0,1,2,5,4,3)
def path_possible(L,U):
    # Track all exact step-by-step levels, no edges outside the route.
    current=set(range(L[0],U[0]+1))
    for i in PATH[1:]:
        current={x for y in current for x in (y,y-1) if L[i]<=x<=U[i]}
    return bool(current)

def test(name,g,options,w):
    n=len(g)
    sources=[[i] for i in range(n)]+[[0,n-1]]
    totals=Counter()
    @lru_cache(None)
    def ground(h):
        if any(abs(h[i]-h[j])>c for i,links in enumerate(g) for j,c,_ in links):return None
        valid=name=='weak' and all(h[x]>=h[y] for x,y in zip(PATH,PATH[1:]))
        return valid,[[ (y,h[y]) for y in walk(g,h,s)] for s in sources]
    for index,box in enumerate(product(options,repeat=n)):
        lo,hi=zip(*box)
        tight=tighten(g,lo,hi)
        expected=[[-1]*n for s in sources]
        count=0
        path=False
        for h in product(*(range(a,b+1) for a,b in box)):
            obs=ground(h)
            if obs is None:continue
            count+=1
            path |= obs[0]
            for best,reached in zip(expected,obs[1]):
                for y,value in reached:
                    if value>best[y]:best[y]=value
        assert bool(count)==bool(tight)
        totals['boxes']+=1
        if not count:
            w.writerow([name,index,0,'','','',''])
            continue
        totals['valid']+=1
        totals['surfaces']+=count
        approx=[]
        truth=[]
        for k,s in enumerate(sources):
            labels,h=certify(g,*tight,s)
            loose=propagate(g,lo,hi,s)
            assert [-1 if x is None else x for x in labels]==expected[k]
            a=sum(1<<i for i,x in enumerate(loose) if x is not None)
            b=sum(1<<i for i,x in enumerate(labels) if x is not None)
            assert a|b==a
            approx.append(str(a))
            truth.append(str(b))
            totals['sources']+=1
            totals['over']+=a!=b
            totals['extra_vertices']+=(a^b).bit_count()
            totals['reachable']+=b.bit_count()
        p=q=''
        if name=='weak':
            p=int(path_possible(*tight))
            q=int(path)
            assert q<=p
            totals['path_local']+=p
            totals['path_whole']+=q
            totals['path_over']+=p-q
            if p>q and totals['path_over']==1:print('first path obstruction',index,box,tight)
        w.writerow([name,index,count,' '.join(approx),' '.join(truth),p,q])
    print(name,dict(totals),flush=True)

def main():
    with gzip.GzipFile('cases.csv.gz','wb',mtime=0) as z,io.TextIOWrapper(z) as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('grid index surfaces independent exact path_local path_whole'.split())
        for d,name in enumerate(['weak','strict']):
            test(name,grid(2,3,lambda i,j:(1,d)),list(combinations_with_replacement(range(3),2)),w)
        def mixed(i,j):
            c=1 if j==i+1 else 1+(i+j)%2
            return c,(i+2*j)%(c+1)
        test('mixed',grid(3,3,mixed),[(0,0),(0,2),(2,2)],w)
if __name__=='__main__':main()
