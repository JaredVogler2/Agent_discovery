"""Direct checks for planned equal-margin and nonlinear examples."""
from events import event,boundary,sign,sqrt,cos,pi,exp
import csv

def gap(D,h,cap=1):
    return event(3,2,cap,D,h)-event(2.5,1,cap,D,h)

def H(D):
    return 2.5-sqrt(D)

def schedule(kind,V):
    v=min(1,V)
    def slope(D):
        return v*(4-D)/3 if kind=='affine' else min(v,.5*(4-D))
    if kind=='affine':
        D=4 if v<=.75 else (1.5/v)**2
    else:
        D=4-2*v
    r=(.5+slope(D)-H(D))/2
    return r,D,lambda d:.5-r+slope(d)

def wave(D,n):
    return H(D)-cos(2*pi*n*(D-1)/3)/(1000*n*n)

def run():
    with open('margins.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('kind V margin D h_left h_mid h_right gap_left gap_mid gap_right'.split())
        for kind in ('affine','lipschitz'):
            for V in (0,.5,.75,1,2):
                r,D,line=schedule(kind,V)
                points=[1,D,4]
                hs=[line(d) for d in points]
                gaps=[gap(d,h) for d,h in zip(points,hs)]
                if r>0:
                    assert min(H(1)-hs[0],hs[1]-H(D),H(4)-hs[2])>=r-1e-14
                    assert list(map(sign,gaps))==[-1,1,-1]
                    for d,h,orientation in zip(points,hs,(-1,1,-1)):
                        for shift in (-.999*r,.999*r):
                            assert sign(gap(d,h+shift))==orientation
                        assert abs(gap(d,h,0)-gap(d,h,1))<1e-12
                out.writerow([kind,V,r,D,*hs,*gaps])
    for n in (2,3,9,25):
        signs=[sign(gap(D,wave(D,n))) for D in [1+3*k/(2*n) for k in range(2*n+1)]]
        assert signs==[-1,1]*n+[-1]
        print('smooth example',n,'changes',len(signs)-1)
    q=exp(1)-1
    switch=1/q**2
    print('plateau switch',switch)
    for D in (.125,.25,switch,.5,1,4):
        h=2.5-.5/q-.5*q*D if D<=switch else H(D)
        assert abs(gap(D,h))<1e-12
        assert abs(h-boundary(2.5,.5,2,1,1,D)[0])<1e-12
        print('D, capped boundary, uncapped boundary',D,h,H(D))

if __name__=='__main__':run()
