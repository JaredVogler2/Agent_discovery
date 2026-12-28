"""Compute passive frequencies with pressure/flow transfer matrices."""
import numpy as np
import csv
from design import L,A,B,E,H,G,C,lower,budget,emit


def roots(lengths,pos,shares,jump=G,hot=True,vent=False,travel_only=False):
    # Each row of pos, shares is a separate profile.
    n,p=pos.shape
    speed=343000*np.exp((G if hot else 0)-jump*np.column_stack((np.zeros(n),shares.cumsum(axis=1))))
    end=lengths-(22.5 if vent else 0.)
    x=np.minimum(pos[:,:,None],end)
    x=np.concatenate((np.zeros((n,1,len(L))),x,np.broadcast_to(end,(n,1,len(L)))),axis=1)
    tau=np.diff(x,axis=1)/speed[:,:,None]
    z=np.broadcast_to(343000/speed[:,:,None],tau.shape)
    if travel_only: z=np.ones_like(z)
    if vent:
        idx=(pos[:,:,None]<end).sum(axis=1)
        local=speed[np.arange(n)[:,None],idx]
        tau=np.concatenate((tau,(10/local)[:,None,:]),axis=1)
        z=np.concatenate((z,(2.25*343000/local)[:,None,:]),axis=1)
    # Phase jumps sum to <= (G + log(2.25))/2 < .42 radians in absolute value.
    target=np.array([.5,1.5])[:,None,None]*np.pi
    def pressure(omega):
        p,u=np.ones_like(omega),np.zeros_like(omega)
        for dt,h in zip(tau.transpose(1,0,2),z.transpose(1,0,2)):
            angle=omega*dt
            c,s=np.cos(angle),np.sin(angle)
            p,u=c*p-h*s*u,s*p/h+c*u
        return p*np.array([1,-1])[:,None,None]
    lo=(target-.43)/tau.sum(axis=1)
    hi=(target+.43)/tau.sum(axis=1)
    assert np.all(pressure(lo)>0) and np.all(pressure(hi)<0)
    for _ in range(52):
        mid=(lo+hi)/2
        left=pressure(mid)>0
        lo=np.where(left,mid,lo)
        hi=np.where(left,hi,mid)
    hz=(lo+hi)/(4*np.pi)
    return hz,C*np.log(hz[1]/(3*hz[0]))


def main():
    w=np.array([int(r['numerator']) for r in csv.DictReader(open('weights.csv'))])/10000
    jumps=np.arange(A,B+1)[:,None]
    x=np.arange(85,450,10.)
    profiles=np.vstack([np.full(37,1/37),np.random.default_rng(8243).dirichlet(np.ones(37),size=100)])
    emit('profiles','id '+' '.join(str(int(t)) for t in x),[[i,*v] for i,v in enumerate(profiles)])
    rows=[]
    vents=[]
    _,coldvent=roots(L,jumps[:1],np.ones((1,1)),0,False,True)
    print('cold vent contrasts',coldvent[0])
    for tag,pos,shares in [('jump',jumps,np.ones_like(jumps)),('steps',np.broadcast_to(x,profiles.shape),profiles)]:
        left=np.minimum(pos,B-1)
        expected=H*G*np.sum(shares[:,:,None]*lower(left[:,:,None],left[:,:,None]+1),axis=1)
        cases=[]
        for delta in [-E,0,E]:
            freq,d=roots(L+delta,pos,shares)
            assert (d>=expected-1e-7).all()
            assert ((d-expected)@w>=-1e-7).all()
            cases.append(d)
            for i in range(len(pos)):
                name=int(pos[i,0]) if tag=='jump' else i
                rows.extend([tag,name,delta,h,f,g,r,y] for h,f,g,r,y in zip(L,*freq[:,i],d[i],expected[i]))
            if delta==0:
                ideal=d
                if tag=='jump':
                    endpoints=np.minimum(d[0],d[-1])
                    print('jump endpoints',d[0],d[-1],'overlap',2*budget()-endpoints)
                    assert np.all(endpoints<=2*budget())
        # Allow different tested length errors at each opening.
        envelope=np.min(cases,axis=0)
        print(tag,'smallest weighted margin in tested lengths',np.min((envelope-2*budget())@w))
        freq,d=roots(L,pos,shares,vent=True)
        change=d-coldvent
        gap=(change-2*budget())@w
        print(tag,'terminal vent margin min max failures',gap.min(),gap.max(),int((gap<=0).sum()),len(gap))
        for i in range(len(pos)):
            name=int(pos[i,0]) if tag=='jump' else i
            vents.extend([tag,name,h,f,g,t,y,z] for h,f,g,t,y,z in zip(L,*freq[:,i],coldvent[0],change[i],ideal[i]))
    emit('ideal','profile id offset length f1 f2 cents lower',rows)
    emit('vent','profile id length f1 f2 cold_cents change ideal',vents)
    for hot in [True,False]:
        f,d=roots(L,jumps[:1],np.ones((1,1)),0,hot)
        print('uniform hot',hot,'max abs cents',np.max(abs(d)))
        assert np.max(abs(d))<1e-7
    f,d=roots(L,jumps,np.ones_like(jumps),travel_only=True)
    print('travel time only max abs cents',np.max(abs(d)))
    assert np.max(abs(d))<1e-7
    f,d=roots(L,np.array([[150]]),np.ones((1,1)),-G,False)
    print('reversed',d[0])
    assert (d<0).all()


if __name__=='__main__':main()
