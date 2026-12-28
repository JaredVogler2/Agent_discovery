"""Independent 16-bit test using differences of complex antiderivatives."""
import numpy as np

r = np.genfromtxt('inputs.csv',delimiter=',',names=True)
x = r['j']/256
cycles = abs(x+r['n'])
rho = r['T']/r['d']
pi = np.pi
eps = .5/65535
frames = []
for start,width,gain in [(0,1,r['gain1']),(rho,.8,r['gain2'])]:
    t = np.arange(256) + np.asarray(start).reshape(-1,1)
    raw = np.full((len(x),256),.5)
    for k,phase,strength in [(1,r['phi'],gain),(2,r['psi'],gain*r['harm'])]:
        omega = 2j*pi*k*cycles[:,None]
        term = np.exp(omega*t+2j*pi*phase[:,None])*np.expm1(omega*width)/(omega*width)
        raw += strength[:,None]*term.real
    assert raw.min()>0 and raw.max()<1
    spec = np.fft.fft(np.rint(65535*raw)/65535)/256
    if width==1:
        spectrum = abs(spec[:,1:129])
        assert np.all(spectrum.argmax(axis=1)+1==r['j'])
        peaks = np.sort(spectrum,axis=1)
        assert np.all(peaks[:,-1]-peaks[:,-2]>2*eps)
    frames.append([spec[np.arange(len(x)),(k*r['j']).astype(int)] for k in (1,2)])
(a,b),(c,d)=frames
def triple(p,q,s):
    z = q*p.conj()**2*abs(s)**3
    return z,(abs(q)+eps)*(abs(p)+eps)**2*(abs(s)+eps)**3-abs(z)
left,lerr = triple(c,d,a)
right,rerr = triple(a,b,c)
angle = np.angle(c*a.conj())/(2*pi)
error = (np.arcsin(eps/abs(a))+np.arcsin(eps/abs(c)))/(2*pi)

counts = np.zeros((4,len(x)),dtype=int)
for n in range(-4,5):
    y=n+x
    u=.8*y%1
    f,g=np.cos(pi*x),np.cos(pi*u)
    bound = abs(f)*lerr+abs(g)*rerr
    signed = abs(f*left-g*right)<=bound
    simple = abs(abs(f*left)-abs(g*right))<=bound
    residual = angle-(u-x)/2-1000.5*y
    timing = abs(residual-np.rint(residual))<=error+.06*abs(y)
    assert np.all((r['n']!=n)|(signed&timing))
    counts += np.array([signed&timing,timing,signed,simple&timing])
for label,col in zip(['joint','timing','signed','unsigned+timing'],counts):
    print(label, int(sum(col==1)),len(x))
