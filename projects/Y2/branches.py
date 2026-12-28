"""Closed inlet and two open exits, conservative junction."""
import numpy as np
from design import emit,budget,C,G
import csv


def arms(length,end,radius,x,shares,initial=G):
    """One geometry, parallel profiles. Orient every arm toward its junction."""
    j=length-22.5
    n=x.shape[0]
    edges=np.column_stack([np.zeros(n),x,np.full(n,end)])
    speed=343000*np.exp(initial-G*np.column_stack([np.zeros(n),shares.cumsum(axis=1)]))
    z=343000/speed
    a=np.diff(np.minimum(edges,j))/speed
    b=np.diff(np.maximum(edges,j))/speed
    local=speed[np.arange(n),(x<j).sum(axis=1)]
    return [(a,z,True),(b[:,::-1],z[:,::-1],False),
            ((10/local)[:,None],((7.5/radius)**2*343000/local)[:,None],False)]


def junction(omega,network):
    # Unwrap by comparison to free travel, since phase errors of an arm
    # are at most half its total log impedance variation.
    psi=[]
    count=flux=0
    for tau,z,closed in network:
        p=np.full_like(omega,float(closed))
        u=1-p
        for dt,h in zip(tau.T,z.T):
            if not dt.any(): continue
            t=omega*dt
            a,b=np.cos(t),np.sin(t)
            p,u=a*p-b*h*u,b*p/h+a*u
        free=omega*tau.sum(axis=1)+(0 if closed else np.pi/2)
        angle=np.arctan2(u*z[:,-1],p)
        angle+=2*np.pi*np.rint((free-angle)/(2*np.pi))
        count=count+np.floor((angle+np.pi/2)/np.pi)-int(not closed)
        flux=flux-u/np.where(p==0,1e-100,p)
        psi.append((p,u))
    (p,u),(a,v),(b,w)=psi
    det=u*a*b+p*v*b+p*a*w
    return count+(flux<0),det


def roots(network,ranks,ref=None):
    if ref is None:
        lo=np.full((len(ranks),1),.1)
        hi=np.full_like(lo,2*np.pi*5000)
    else:
        v=ref[:,None]*2*np.pi
        lo=v*(1-1e-8)
        hi=v*(np.exp(G)+1e-8)
    assert (junction(lo,network)[0]<ranks[:,None]).all()
    assert (junction(hi,network)[0]>=ranks[:,None]).all()
    for _ in range(51):
        mid=(lo+hi)/2
        side=junction(mid,network)[0]<ranks[:,None]
        lo=np.where(side,mid,lo)
        hi=np.where(side,hi,mid)
    center=(lo+hi)/2
    residual=abs(junction(center,network)[1]).max()
    assert residual<1e-9, residual
    return center/(2*np.pi),residual


def main():
    jumps=np.arange(80,451)[:,None]
    y=np.loadtxt('profiles.csv',delimiter=',',skiprows=1)[:,1:]
    steps=np.broadcast_to(np.arange(85,450,10),y.shape)
    w=np.array([.2209,.7791])
    cost=2*budget()[[0,-1]]
    rows,base,summary=[],[],[]
    worst=uniform=0
    empty=np.empty((1,0))
    for D in range(620,701,20):
        for r in [4,5,6]:
            cold=[]
            for length in [180,600]:
                allfreq,err=roots(arms(length,D,r,empty,empty,0.),np.arange(1,11))
                target=343000*np.array([1.,3.])/(4*length)
                rank=abs(allfreq-target).argmin(axis=0)+1
                assert rank[0]<rank[1]
                ref=allfreq[rank-1,0]
                cold.append((length,rank,ref))
                base.append([D,r,length,*rank,*ref,*allfreq[:,0]])
                hot,err2=roots(arms(length,D,r,empty,empty),rank,ref)
                uniform=max(uniform,np.max(abs(C*np.log(hot[:,0]/ref/np.exp(G)))))
                worst=max(worst,err,err2)
            for tag,x,shares in [('jump',jumps,np.ones_like(jumps)),('steps',steps,y)]:
                changes=[]
                freqs=[]
                for length,rank,ref in cold:
                    f,err=roots(arms(length,D,r,x,shares),rank,ref)
                    worst=max(err,worst)
                    freqs.extend(f)
                    changes.append(C*np.log((f[1]/f[0])/(ref[1]/ref[0])))
                change=np.array(changes).T
                margin=(change-cost)@w
                overlap=(abs(change)<=cost).all(axis=1)
                assert min(np.min(abs(margin)),np.min(abs(abs(change)-cost)))>1e-6
                ids=jumps[:,0] if tag=='jump' else np.arange(len(x))
                summary.append([D,r,tag,margin.min(),ids[np.argmin(margin)],np.sum(margin<=0),overlap.sum(),len(x)])
                for i,k in enumerate(ids):
                    rows.append([D,r,tag,k,*[v[i] for v in freqs],*change[i],margin[i],int(overlap[i])])
    assert uniform<1e-7
    print('max determinant residual',worst,'uniform error cents',uniform)
    emit('cold','end radius length n1 n2 first second '+' '.join(f'f{i}' for i in range(1,11)),base)
    emit('branch','end radius profile id short1 short2 long1 long2 short_cents long_cents margin overlap',rows)
    emit('summary','end radius profile min_margin id nonpositive overlap n',summary)


if __name__=='__main__': main()
