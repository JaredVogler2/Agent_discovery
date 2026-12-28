"""Known offset tests, including three-port implementation."""
from study import angle,line,emit,cases,np,m


def threshold(theta,q,g):
    t=m.sqrt(1-g)
    b=m.cos(theta)*m.sin(abs(q))
    return m.asin(m.sin(theta)*(1-t)/m.sqrt((2+2*b)*(1+t*t+2*b*t)))


def measured(theta,q,x,y,delay):
    out=0.
    for phi,rot in [(theta,np.exp(1j*q)),(m.pi-theta,np.exp(-1j*q))]:
        a=line(phi,x*rot,0.)
        for sig in [-1,1]:
            out=np.maximum(out,angle(a,line(phi,y*rot,sig*delay)))
    return out


def direct(theta,g):
    # The origin for pressure here is the shared first port.
    def ports(r):
        return tuple(np.exp(1j*x)+r*np.exp(-1j*x) for x in (0,theta,m.pi-theta))
    u,v=ports(1.),ports(m.sqrt(1-g))
    return max(angle((u[0],u[i]),(v[0],v[i])) for i in [1,2])


def invert(theta,q,eps):
    lo,hi=0.,1.
    for _ in range(65):
        mid=(lo+hi)/2
        if threshold(theta,q,mid)>2*eps:
            hi=mid
        else:
            lo=mid
    return (lo+hi)/2


def main():
    rng=np.random.default_rng(31094)
    phases=np.exp(1j*np.deg2rad(np.arange(0,360,10)))
    delays=np.deg2rad(np.arange(0,360,15))
    rows,limits=[],[]
    angles,gaps,eps=cases()
    for degrees in angles:
        theta=m.radians(degrees)
        for g in gaps:
            for f in (-1,-.5,0,.5,1):
                q=f*(m.pi/2-theta)
                n=20000
                first=rng.uniform(0,1-g,n)
                x=np.sqrt(1-first)*np.exp(1j*rng.uniform(0,2*m.pi,n))
                y=np.sqrt(np.maximum(0,1-g-first))*np.exp(1j*rng.uniform(0,2*m.pi,n))
                random=measured(theta,q,x,y,rng.uniform(0,2*m.pi,n)).min()
                t=m.sqrt(1-g)
                grid=measured(theta,q,phases[:,None,None],t*phases[None,:,None],delays[None,None,:]).min()
                extreme=-1j if q>=0 else 1j
                witness=measured(theta,q,extreme,t*extreme,0)
                pred=threshold(theta,q,g)
                port=''
                if f==1:
                    port=direct(theta,g)
                    assert abs(port-pred)<1e-9
                assert min(random,grid)>=pred-1e-9 and abs(witness-pred)<1e-9
                rows.append([degrees,g,f,pred,random,grid,witness,port])
        for e in eps:
            limits.append([degrees,e,*[invert(theta,f*(m.pi/2-theta),m.radians(e)) for f in (0,.5,1)]])
    emit('offset','theta gap fraction predicted random_min grid_min witness direct',rows)
    emit('offset-limits','theta epsilon centered half shared',limits)


if __name__=='__main__':
    main()
