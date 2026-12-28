"""Post hoc breadth correction. Numerical outer and inner endpoint search on rounded matches only."""
import csv
import itertools
from heapq import heappush, heappop
from math import exp
import numpy as np
from boxes import allowed
from infer import constraints,project

T=np.array([200,400,600])
start,end=4*(T-80),4*(T+80)


def limits(rows,bits):
    boxes=[]
    for row in rows:
        boxes.append(tuple((int(row[f'left{bits}_{i}'])+j)/(2**bits) for i in (1,2,3) for j in (0,1)))
    outer = np.array([constraints(row,bits)[2] for row in rows])
    lo,hi = project(T,outer)
    gates = [(int(s),int(e),box,float(x)+1e-7,float(y)-1e-7)
             for s,e,box,(x,y) in zip(start,end,boxes,outer)]

    def accepts(l,u,b,c,tol):
        return all(allowed(exp(-3600/(b+l*s)),exp(-3600/(c+u*e)),box,tol)
                   for s,e,box,_,_ in gates)

    def solve(sign):
        queue=[]
        best=float('inf')
        arg=float('nan')

        def add(l,u,b,c):
            if (l if sign>0 else -u)>=best:
                return
            for s,e,_,x,y in gates:
                b=max(b,y-e*u)
                c=min(c,x-s*l)
            if b<=c and accepts(l,u,b,c,1e-11):
                heappush(queue,((l if sign>0 else -u)-(u-l),l,u,b,c))

        add(lo-1e-10,hi+1e-10,0.,float('inf'))
        n=0
        while queue and n<100000 and best-queue[0][0]>.00195:
            priority,l,u,b,c = heappop(queue)
            n+=1
            m=(l+u)/2
            d=(b+c)/2
            if sign*m<best and accepts(m,m,d,d,-1.e-12):
                best,arg=sign*m,d
            if (u-l)*1600>c-b:
                add(l,m,b,c)
                add(m,u,b,c)
            else:
                add(l,u,b,d)
                add(l,u,d,c)
        outer=min([best]+[(l if sign>0 else -u) for _,l,u,b,c in queue])
        return sign*outer,sign*best,arg,n

    return lo,hi,*solve(1),*solve(-1)


def main():
    with open('inputs.csv') as stream,open('balanced.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('case bits old_min old_max min_outer min_inner min_B min_steps max_outer max_inner max_B max_steps'.split())
        data = [r for r in csv.DictReader(stream) if r['mode']=='normal']
        for bits in (12,16,20):
            records=[]
            for k,group in itertools.groupby(data,key=lambda x:x['case']):
                rows=list(group)
                ans=limits(rows,bits)
                writer.writerow([k,bits,*ans])
                records.append((*ans,float(rows[0]['alpha'])))
            l,u,a,b,_,m,c,d,_,n,t=np.array(records).T
            print(bits,'max steps',int(max(max(n),max(m))),'max endpoint gap',round(max(max(b-a),max(c-d)),8),
                  'median gain',round(np.median(1-(c-a)/(u-l)),8),
                  'median outer width',round(np.median(c-a),8),
                  'misses',sum((a>t+1e-7)|(c<t-1e-7)),flush=True)
            assert np.isfinite(records).all()


if __name__=='__main__':
    main()
