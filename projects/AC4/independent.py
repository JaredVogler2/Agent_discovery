"""Independent root mean square bound on the primary staggered layout."""
import numpy as np

def lower(r):
    # E[Y] lies between c and sqrt(c²+a²/2), where Y is radius in disk c.
    # E[(Y-r)²] <= (c-r)² + a²/2 by the lower bound on E[Y].
    a=.10
    z=np.zeros_like(r)
    for c in np.arange(.5,12):
        val=1-np.sqrt(c*c+a*a/2)/12-.18*np.sqrt((r-c)**2+a*a/2)
        z=np.maximum(z,val)
    return z

def integrate(n,profile,L):
    x=(np.arange(n//2)+.5)*12/n
    tile=np.zeros((len(x),len(x)))
    for y in (x,12-x):
        for z in (x,12-x):
            r=np.hypot(y[:,None],z[None,:])
            tile+=profile(r)
    k=tile.size//4
    value=np.partition(tile.ravel(),k)[:k].mean()
    pad=4*L*np.sqrt(2)*6/n+1.e-9
    return np.array([value-pad,value,value+pad])*3/np.pi

if __name__=='__main__':
    for n in [1024,2048,4096]:
        print(n,'nominal',integrate(n,lambda r:np.maximum(1-r/12,0),1/12))
        for e in [0,.005]:
            print(n,'S',e,integrate(n,lambda r:np.maximum(lower(r)-e,0),.18))
