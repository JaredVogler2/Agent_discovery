"""Independent 16-bit test using differences of complex antiderivatives."""
import numpy as np

r = np.genfromtxt('continuous.csv',delimiter=',',names=True)
x = r['x']
cycles = abs(x+r['n'])
rho = r['T']/r['d']
pi = np.pi
eps = .5/65535
frames = []
for start,width,gain in [(0,1,r['gain1']),(rho,.8,r['gain2'])]:
    t = np.arange(512) + np.asarray(start).reshape(-1,1)
    raw = np.full((len(x),512),.5)
    for k,phase,strength in [(1,r['phi'],gain),(2,r['psi'],gain*r['harm'])]:
        omega = 2j*pi*k*cycles[:,None]
        term = np.exp(omega*t+2j*pi*phase[:,None])*np.expm1(omega*width)/(omega*width)
        raw += strength[:,None]*term.real
    assert raw.min()>0 and raw.max()<1
    spec = np.fft.fft(np.rint(65535*raw)/65535)/512
    if width==1:
        spectrum = abs(spec[:,1:257])
        j=spectrum.argmax(axis=1)+1
        assert np.max(abs(x-j/512))<1/512
        peaks = np.sort(spectrum,axis=1)
        clear=peaks[:,-1]-peaks[:,-2]>2*eps
    frames.append([spec[np.arange(len(x)),(k*j).astype(int)] for k in (1,2)])
(a,b),(c,d)=frames
def triple(p,q,s):
    z = q*p.conj()**2*abs(s)**3
    return z,(abs(q)+eps)*(abs(p)+eps)**2*(abs(s)+eps)**3-abs(z)
left,lerr = triple(c,d,a)
right,rerr = triple(a,b,c)
angle = np.angle(c*a.conj())/(2*pi)
error = (np.arcsin(eps/abs(a))+np.arcsin(eps/abs(c)))/(2*pi)

# Deliberately apply exact-grid tests to the wrong frequency.
x=j/512
y=x+r['n']
u=.8*y%1
f,g=np.cos(pi*x),np.cos(pi*u)
signed=abs(f*left-g*right)<=abs(f)*lerr+abs(g)*rerr
residual=angle-(u-x)/2-1000.5*y
timing=abs(residual-np.rint(residual))<=error+.06*abs(y)
print('16-bit rounded losses',int(sum(clear&~(signed&timing))),len(x))
