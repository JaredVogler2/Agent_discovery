"""Count union components directly via signed quadrant antiderivatives."""
import numpy as np
from scipy.ndimage import label,generate_binary_structure
from itertools import product
from math import sqrt
def quadrant(x,y,r):
    a=np.minimum(abs(x),r)
    b=np.minimum(abs(y),r)
    m=np.minimum(a,np.sqrt(r*r-b*b))
    def arc(z):
        return (r*r*np.arcsin(z/r)+z*np.sqrt(r*r-z*z))/2
    return np.sign(x)*np.sign(y)*(m*b+arc(a)-arc(m))

def direct(k,degree,g,r):
    v=(r+g/2)*np.array(k)/np.linalg.norm(k)
    size=np.ceil(v+r+2).astype(int)
    u,w=np.mgrid[-size[0]:size[0]+1,-size[1]:size[1]+1]
    adj=generate_binary_structure(2,degree//4)
    merges=points=near=0
    for i,j in product(range(16),repeat=2):
        x=u+(i+.5)/16
        y=w+(j+.5)/16
        def image(s):
            a=x-s*v[0]
            b=y-s*v[1]
            val=sum(h*m*quadrant(a+h*.5,b+m*.5,r) for h,m in product([-1,1],repeat=2))
            return val,a*a+b*b
        l,d=image(-1)
        z,e=image(1)
        threshold=l+z>=.5
        near+=np.count_nonzero(abs(l+z-.5)<1e-10)
        assert np.array_equal(threshold,(l>=.5)|(z>=.5))
        dist=np.minimum(d,e)
        assert ((dist>r*r-.5)|threshold).all()
        assert ((dist<=r*r)|~threshold).all()
        n=label(threshold,adj)[1]
        assert n in [1,2]
        merges+=n==1
        points+=label(dist<=r*r,adj)[1]==1
    print(k,degree,g,r,merges,points,near)

for k,c,g in [((1,0),4,.9),((1,1),8,1.2),((4,3),8,1.32),((1,sqrt(2)),8,1.2)]:
    for r in (2,4,8,16):direct(k,c,g,r)
for k,c,g in product([(1,0),(1,1)],(4,8),(1/sqrt(2),1,sqrt(2))):direct(k,c,g,4)
