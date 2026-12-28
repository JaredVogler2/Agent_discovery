import csv,itertools,math
import numpy as np
from scipy.optimize import linprog
from contact import widths,array,lock


def pair():
    with open('pair.csv') as f:
        r=next(csv.DictReader(f))
    return int(r['k']),int(r['l']),[array(r[m+'_word']) for m in ['min','max']]


def directions(A,k,l):
    return [(A,k,l),(1-A.T,l,k)]


def class_mask(A,k,l):
    mask=0
    counts=np.zeros((2,3,2),int)
    for axis,(M,i,j) in enumerate(directions(A,k,l)):
        for a,b in itertools.product(range(6),repeat=2):
            if M[a,b]==M[a,(b+1)%6]:
                continue
            q=widths(j)[b]+widths(j)[(b+1)%6]-2
            w=widths(i)[a]-1
            mask|=1<<int(2*q+w)
            counts[axis,q,w]+=1
    return mask,counts


def forces(A,k,l,a,t,r):
    curves=[]
    e=np.arange(101)/1000
    for M,i,j in directions(A,k,l):
        total=np.zeros_like(e)
        for u,v in itertools.product(range(6),repeat=2):
            w=a*widths(i,r)[u]
            g=1-a*(widths(j,r)[v]+widths(j,r)[(v+1)%6])/2
            dy=t*int(M[u,v]!=M[u,(v+1)%6])
            L=np.hypot(g+e,dy)
            total+=w*(L-L[0])*(g+e)/(L[0]*L)
        curves.append(total)
    return np.array(curves)


def lp(A,k,l,a,t,s,r,angle):
    # Each crossing yields four corners from intersecting strip boundaries.
    g=math.radians(angle)
    b,c=math.sin(g),math.cos(g)
    intervals=[]
    for M,i,j in directions(A,k,l):
        own=a*widths(i,r)
        across=a*widths(j,r)
        if np.max(own+np.roll(own,1))>2*c:
            return False
        for u in range(6):
            plateaus=[]
            for v in range(6):
                corners=[v+(b*eta-xi)/c for eta in (-own[u]/2,own[u]/2)
                         for xi in (-across[v]/2,across[v]/2)]
                plateaus.append((min(corners),max(corners),2*int(M[u,v])-1))
            intervals.append(plateaus)
    # Sorted nodes include all interval ends, with wrap-around.
    lower=[]
    upper=[]
    slopes=[]
    for line in intervals:
        nodes=sorted(set(x%6 for l,h,z in line for x in (l,h)))
        start=len(lower)
        for idx,x in enumerate(nodes):
            active={z for l,h,z in line if any(l-1e-10<=x+p<=h+1e-10 for p in (-6,0,6))}
            if len(active)!=1:
                return False
            z=active.pop()
            lower.append(z*t/2 if z>0 else -t/2)
            upper.append(z*t/2 if z<0 else t/2)
            nxt=(idx+1)%len(nodes)
            slopes.append((start+idx,start+nxt,s*((nodes[nxt]-x)%6)))
    n=len(lower)
    G=np.zeros((n,n))
    b=np.zeros(n)
    for j,(u,v,B) in enumerate(slopes):
        G[j,u]=1
        G[j,v]=-1
        b[j]=B
    result=linprog(np.zeros(n),np.vstack((G,-G)),np.r_[b,b],bounds=list(zip(lower,upper)),method='highs',
                   options={'primal_feasibility_tolerance':1e-9})
    assert result.status in (0,2),result.message
    return result.success


def main():
    k,l,cells=pair()
    masks=[]
    for A in cells:
        m,h=class_mask(A,k,l)
        masks.append(m)
        print('switch counts (narrow,broad) per pair class',h.tolist())
    runs=list(itertools.product((.23,.25,.27),(.03,.04,.05),(.4,.5,.6),(2,)))
    runs.extend([(.25,.04,.5,r) for r in (1,1.9,2.1)])
    with open('stress.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('a t S ratio low high gap low_link high_link max_abs max_rel'.split())
        for a,t,s,r in runs:
            result=[lock(k,l,m,a,t,s,r) for m in masks]
            (lo,L),(hi,H)=result
            for A,(theta,_) in zip(cells,result):
                assert lp(A,k,l,a,t,s,r,theta-1e-4)
                assert not lp(A,k,l,a,t,s,r,theta+1e-4)
            x,y=[forces(A,k,l,a,t,r) for A in cells]
            diff=np.abs(x-y)
            rel=np.max((diff[:,1:])/np.minimum(x[:,1:],y[:,1:]))
            if r in [1,2]:
                assert diff.max()<1e-10
            out.writerow([a,t,s,r,lo,hi,hi-lo,L,H,diff.max(),rel])
    print('passed',len(runs)*4,'contact tests')


if __name__=='__main__':
    main()
