"""Minimum variation in actual marine errors, independent of their covariance."""
from check import *

def project(x,m,lab,delay):
    terrestrial,_=calc(x,m,Q(1),lab)
    parts=[]
    sigma=[]
    for a,b in terrestrial:
        for p,q in pairwise(data()):
            t,T=p[0],q[0]
            if T<a-delay or t>b+delay:continue
            values=[]
            for j in (max(t,a-delay),min(T,b+delay)):
                f=Q(j-t,T-t)
                values.append((Q(j),mix(p[3],q[3],f),mix(p[4],q[4],f)))
                sigma.append(values[-1][-1])
            low=m-max(x[1] for x in values)-lab
            high=m-min(x[1] for x in values)+lab
            parts.append(((low,high),values,(a,b)))
    return merge(k for k,v,r in parts),parts,sigma

def recover(m,lab,delay,parts,target,offset):
    for (l,h),((t,v,r),(T,V,R)),(a,b) in parts:
        if l<=target<=h:
            left,right=clip(v-lab,V-lab,v+lab,V+lab,m-target)
            for f in (left,right):
                mt=mix(t,T,f)
                at=max(a,mt-delay)
                err=target-offset
                cap=mix(r,R,f)
                if abs(err)<=cap:
                    assert a<=at<=b and abs(mt-at)<=delay
                    assert abs(m-mix(v,V,f)-offset-err)<=lab
                    return at,mt,err,cap
    raise ValueError('unresolved witness')

def solve(pairs,lab,delay):
    sets,parts,sigmas=zip(*(project(x,m,lab,delay) for x,m in pairs))
    def assess(triple):
        low=max(l for l,h in triple)
        high=min(h for l,h in triple)
        offset=(low+high)/2
        choices=[max(l,min(offset,h)) for l,h in triple]
        return max(low-high,0),offset,choices
    spread,offset,chosen=min(map(assess,product(*sets)))
    vals=[recover(m,lab,delay,p,q,offset) for (_,m),p,q in zip(pairs,parts,chosen)]
    assert all(x[0]<=y[0] and x[1]<=y[1] for x,y in pairwise(vals))
    errs=[v[2] for v in vals]
    assert max(errs)-min(errs)==spread
    cap=max(map(max,sigmas))-min(map(min,sigmas))
    return [[lab,delay,spread,cap,offset,x,m,encode(z),*v] for (x,m),z,v in zip(pairs,sets,vals)]

if __name__=='__main__':
    with open('triples.csv') as f:
        pairs=[tuple(map(int,r[3:])) for r in list(csv.reader(f))[1:4]]
    assert pairs==[(1040,1591),(1145,1723),(1260,1768)]
    with open('spread.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('lab delay spread sigma_span delta x m q_set terrestrial marine epsilon cap'.split())
        for lab,delay in product([20,25],[0,5]):
            out.writerows(solve(pairs,lab,delay))
