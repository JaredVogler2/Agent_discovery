"""Independent review from protocol. Direct quadrature matrices, no Welch call."""
from itertools import product
import numpy as np
import mpmath as mp

def response(n,tones,taper):
    t=np.arange(9*n//2)
    phase=2*np.pi*np.outer(t,[u/n for u,a in tones])
    basis=np.stack([np.cos(phase),-np.sin(phase)],axis=-1).reshape(len(t),-1)
    y=np.array([basis[j:j+n] for j in range(0,4*n,n//2)])
    matrix=np.exp((-2j*np.pi/n)*np.outer(np.arange(1,6),np.arange(n)))*taper/taper.sum()
    return np.array([matrix@v for v in (y,y-y.mean(axis=1,keepdims=True))])

def panel(n,tones,taper,m):
    angles=np.array(list(product(range(8),repeat=len(tones))))*np.pi/4
    weights=np.stack([np.cos(angles),np.sin(angles)],axis=-1)
    weights*=np.array([a for u,a in tones])[None,:,None]
    z=response(n,tones,taper)[:,:m]@weights.reshape(len(weights),-1).T
    p=2*np.mean(abs(z)**2,axis=1)
    gap=p[:,0]-p[:,3]
    peaks=np.min(np.stack((p[:,0]-p[:,1],p[:,3]-p[:,2],p[:,3]-p[:,4])),axis=(0,1))
    up=(gap[0]<-1e-12)&(gap[1]>1e-12)
    down=(gap[0]>1e-12)&(gap[1]<-1e-12)
    return len(weights),sum(up&(peaks>1e-12)),sum(down&(peaks>1e-12)),max(np.ptp(p,axis=2).flat)

for mode in ['periodic','symmetric','seven','rectangular']:
    for name in 'ABCD':
        count=up=down=0
        spread=0
        for n in [32,64,128,256,512]:
            near=[(1,1/(4*n)),(4,1/(2*n))]
            tones=dict(A=[(.75,1),(4,.9)],B=[(1.25,1),(4,1)],C=near+[(n/2-.5,1)],D=near)[name]
            win={'symmetric':np.hanning(n),'rectangular':np.ones(n)}.get(mode,np.hanning(n+1)[:-1])
            c,u,d,v=panel(n,tones,win,7 if mode=='seven' else 8)
            count+=c
            up+=u
            down+=d
            spread=max(spread,v)
        if mode=='periodic':
            assert spread<1e-12
            assert up==(count if name in 'BC' else 0)
            assert down==(count if name=='A' else 0)
        if mode=='rectangular':assert up==down==0
        print(mode,name,count,up,down)

# DFT of a signed half-integer tone via finite geometric series.
mp.mp.dps=65
for m in range(4,15):
    n=2**m
    def box(u):
        return 2/(1-mp.expjpi(2*u/n))/n
    def power(correct):
        total=0
        for sign in (1,-1):
            u=sign*mp.mpf(n-1)/2
            a=box(u-1)-(box(u)+box(u-2))/2
            if correct:a+=box(u)/2
            total+=abs(a)**2
        return total
    raw,new=power(False),power(True)
    ratio=new/raw*5*mp.pi**6/n**6
    if n>=1024:assert abs(ratio-1)<.01
    print(n,mp.nstr(raw,8),mp.nstr(new,8),mp.nstr(ratio,10))

for n in (16,32,64,128,256):
    u=np.arange(1,16*n)/32
    u=u[u%1!=0]
    t=np.arange(n)
    y=np.exp((2j*np.pi/n)*np.outer(u,t))
    def kernel(y):
        z=np.fft.fft(y*np.hanning(n+1)[:-1],axis=1)/(n/2)
        return abs(z[:,1])**2+abs(z[:,-1])**2
    delta=kernel(y-y.mean(axis=1,keepdims=True))-kernel(y)
    A,B=np.sin(np.pi*np.array([1,2])/n)**2
    s=np.sin(np.pi*u/n)**2
    poly=(1-4*A+2*B)*s*s+(3*A-3*B+2*A*B)*s-A*B
    assert np.all(delta*poly*(s-A)*(s-B)>0)
    print(n,len(u),np.count_nonzero(delta>0))
