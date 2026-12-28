"""Direct evaluation at displaced port locations using the primary audit pairs."""
from independent import settings,angles,np,pi,sin,sqrt,asin,h,p1,p2,delta
count=0
for deg in settings['theta']:
    t=np.deg2rad(deg)
    for g in settings['gap']:
        a=sqrt(1-g)
        for factor in [-1,-.5,0,.5,1]:
            q=factor*(pi/2-t)
            b=np.cos(t)*abs(sin(q))
            limit=asin(sin(t)*(1-a)/sqrt((2+2*b)*(1+a*a+2*b*a)))
            phase=-1j if q>=0 else 1j
            r=np.r_[np.sqrt(1-(1-g)*h)*np.exp(2j*pi*p1),phase]
            s=a*np.r_[np.sqrt(1-h)*np.exp(2j*pi*p2),phase]
            delay=np.r_[np.exp(2j*pi*delta),1]
            distance=np.maximum(angles(t,r*np.exp(1j*q),s*np.exp(1j*q),delay),
                angles(pi-t,r*np.exp(-1j*q),s*np.exp(-1j*q),delay))
            assert abs(distance[-1]-limit)<1e-10 and min(distance)>=limit-1e-10
            count+=len(r)
print(count,'offset pairs including 280 attaining pairs, all within tolerance')
