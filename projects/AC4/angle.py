"""Three angular anchors, plus a transverse witness missed by any collinear disks."""
from geometry import Q,H,F,np,geometry,field,spline,centers,envelope,certificate
from search import ref

centers['T']=range(6000,120000,12000)
pi_lo=F(314159265,10**8)
pi_hi=F(314159266,10**8)
sq2_hi=F(141422,100000)

def floor6(u):
    return int(u*10**6//1)/10**6

def triad(dist,n,err,weak=False,sharp=False):
    # Unit vector projection on disk-center ray ≥ sqrt(1-1/900) ≥ 0.999.
    # The three axial projections have range at least 3/2.
    if weak:
        return 0.
    b=4*err/(3*F(45,100)*F(999,1000))
    table=envelope('T',err=(err+b)*1000)
    radial,_=certificate(table,dist,n,F(18,100))
    factor=(1+sq2_hi) if sharp else 2*sq2_hi
    return floor6(F(str(radial))-factor*b*3/pi_lo)

def transverse(dist,n):
    # Fold to nearest lattice site. The radial part is even in both coordinates.
    # The lobe is even in x and odd in y. Only the nearest lobe can contribute.
    base=field(spline(ref),dist)
    k=dist[0].astype(np.int64)
    y=np.tile(2*np.arange(n//2,dtype=np.int64)+1,n//2)
    assert n<=4096 and 132*H*n*(3*Q)<2**63
    j=np.maximum(3*Q,k)
    a=132*H*y*np.maximum(0,6*Q-j)//(100*n*j)
    u=np.concatenate((base+a,base-a))
    m=len(u)//4
    u.partition(m-1)
    mid=F(int(u[:m].sum()),m*H)
    # 4 radial contributions + one lobe, at most 6 m for folded y.
    guard=(F(1,3)+F(22,100))*6*sq2_hi/n+(F(1,3)+F(88,100))/Q+F(9,H)
    return floor6((mid-guard)*3/pi_hi),-floor6(-(mid+guard)*3/pi_lo)

def sector():
    # Upper bounds on nominal field in side and diagonal regimes.
    assert F(141421,100000)**2<2 and F(244948,100000)**2<6
    assert F(7368,10000)**2 < F(5,4)-sq2_hi/2
    m=max(1,3-F(141421,200000)-F(244948,200000),
          4-F(141421,100000)-2*F(7368,10000))
    sine=1-F(1,6)+F(1,120)-F(1,5040)
    return -floor6(-(m-F(33,100)*sine)*3/pi_lo)

if __name__=='__main__':
    print('any orientation upper',sector())
    for n in [512,4096]:
        d=geometry(n)
        print('n',n,'x ray witness',transverse(d,n))
        for e in [0,1,2,10]:
            print('T',e/2000,triad(d,n,F(e,2000)), 'refinement',triad(d,n,F(e,2000),sharp=True))
        print('weaker location, conservative lower',triad(d,n,F(1,2000),True))
