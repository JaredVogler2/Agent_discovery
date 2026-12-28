"""Independent continuous phase calculation for the highlighted oblique case."""
import numpy as np
from scipy.integrate import quad
R=2048
theta=np.arctan2(3,4)-1.2/np.sqrt(R)
v=(2*R+1.32)*np.array([np.cos(theta),np.sin(theta)])
for i in (-1,0,1):
    for j in (-1,0,1):
        if (i,j)!=(1,1):assert np.linalg.norm(v-[i,j])>2*R
delta=(v-1)/2
K=np.sqrt(74.)
u=abs(delta@[7,5])/K
w=abs(delta@[-5,7])/K
for loss in [0.,.5,.72]:
    r=np.sqrt(R**2-loss)
    d=np.hypot(u,w)
    normal=np.sqrt(r*r-d*d)*w/d
    # Check whether the rightmost point of the left disk lies in the other.
    if (r-2*u)**2+4*w*w<=r*r:normal=r-u
    assert 0<2*K*normal<1
    def length(x):
        a=np.sqrt(max(0,r*r-(x-u)**2))
        b=np.sqrt(max(0,r*r-(x+u)**2))
        return max(0,min(2*a,2*b,a+b-2*w,K))
    val,err=quad(length,0,normal,epsabs=1e-9,limit=300)
    print(loss,2*K*normal,2*val,2*err)
