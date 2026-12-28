"""Continuous linear-speed fronts versus stepped transfer matrices."""
import numpy as np
from design import emit,G,C,budget
from branches import arms,roots
import csv

c0=343000.
ch=c0*np.exp(G)


def speed(x,start,end):
    return ch+(c0-ch)*np.clip((x-start)/(end-start),0,1)


def arm(omega,start,end,outer,j,closed):
    """Propagate (p,Zq) from an outside end toward the junction."""
    p,u=float(closed),float(not closed)
    path=np.sort([outer,j,np.clip(start,min(j,outer),max(j,outer)),np.clip(end,min(j,outer),max(j,outer))])
    if outer>j: path=path[::-1]
    for a,b in zip(path,path[1:]):
        if a==b: continue
        ca,cb=speed(a,start,end),speed(b,start,end)
        slope=(cb-ca)/abs(b-a)
        travel=abs(b-a)/ca if slope==0 else np.log(cb/ca)/slope
        # exp(M t), M=[[0,-omega],[omega,-slope]]
        arg=np.sqrt(omega**2-slope**2/4+0j)*travel
        co=np.real(np.cos(arg))
        si=np.real(np.sinc(arg/np.pi))*travel
        fac=np.exp(-slope*travel/2)
        p,u=fac*((co+slope/2*si)*p-omega*si*u),fac*(omega*si*p+(co-slope/2*si)*u)
    return p,u


def determinant(omega,start,end,j,D,rad):
    p,u=arm(omega,start,end,0,j,True)
    a,v=arm(omega,start,end,D,j,False)
    t=omega*10/speed(j,start,end)
    return (u*a+v*p)*np.sin(t)-p*a*np.cos(t)*(rad/7.5)**2


def solve(record,start,end,slabs):
    from scipy.optimize import brentq
    D,r,L=(int(record[k]) for k in ('end','radius','length'))
    ranks=np.array([int(record[k]) for k in ('n1','n2')])
    ref=np.array([float(record[k]) for k in ('first','second')])
    j=L-22.5
    # For the stepped comparison, jumps occur at each slab boundary,
    # including the two transitions between flats and midpoint slabs.
    x=np.linspace(start,end,slabs+1)
    velocities=np.r_[ch,speed((x[1:]+x[:-1])/2,start,end),c0]
    shares=np.log(velocities[:-1]/velocities[1:])/G
    network=arms(L,D,r,x[None,:],shares[None,:])
    v=speed(j,start,end)
    network[-1]=(np.array([[10/v]]),np.array([[(7.5/r)**2*c0/v]]),False)
    f,error=roots(network,ranks,ref)
    exact=[]
    for k,target in zip(ranks,ref):
        low=target*(1-1e-8)
        high=target*(np.exp(G)+1e-8)
        if k>1: assert float(record['f'+str(k-1)])*np.exp(G)<low
        assert float(record['f'+str(k+1)])>high
        exact.append(brentq(lambda hz:determinant(2*np.pi*hz,start,end,j,D,r),low,high,xtol=1e-12))
    change=lambda z:C*np.log((z[1]/z[0])/(ref[1]/ref[0]))
    return change(exact),change(f[:,0])


def main():
    cold=list(csv.DictReader(open('cold.csv')))
    rows=[]
    cost=2*budget()[[0,-1]]
    for pair in zip(cold[::2],cold[1::2]):
        for width in [10,20,40]:
            for tag,a in [('junction',158-width/2),('early',80)]:
                exact,approx=np.array([solve(r,a,a+width,128) for r in pair]).T
                diff=max(abs(exact-approx))
                if diff>.002:
                    print('required refinement',pair[0]['end'],pair[0]['radius'],width,tag,diff)
                    _,refined=np.array([solve(r,a,a+width,512) for r in pair]).T
                    assert max(abs(exact-refined))<.002
                margin=(exact-cost)@np.array([.2209,.7791])
                assert min(abs(margin),min(abs(abs(exact)-cost)))>1e-6
                rows.append([pair[0]['end'],pair[0]['radius'],tag,width,*exact,*approx,diff,margin,int((abs(exact)<=cost).all())])
    emit('smooth','end radius family width short long step_short step_long error margin overlap',rows)
    print('maximum slab error',max(row[-3] for row in rows))
    for tag in ['junction','early']:
        for width in [10,20,40]:
            group=[r for r in rows if r[2:4]==[tag,width]]
            print(tag,width,'min',min(r[-2] for r in group),'nonpositive',sum(r[-2]<=0 for r in group),'overlap',sum(r[-1] for r in group))


if __name__=='__main__':main()
