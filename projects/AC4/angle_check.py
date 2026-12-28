"""Directional test, direct RMS lower bound and sector mean upper bound."""
from independent import integrate,np

def ten(r):
    z=np.zeros_like(r)
    for c in .6+1.2*np.arange(10):
        val=1-np.sqrt(c*c+.005)/12-.18*np.sqrt((r-c)**2+.005)
        z=np.maximum(z,val)
    return z

a=np.sqrt(2)-1
upper=1+a/3-1/16+(.5-a)*(1-4*a*a)
print('sector nominal mean <=',upper)
print('single ray DU <=',(upper-.33*np.sin(1))*3/np.pi)
for n in [1024,2048,4096]:
    base=integrate(n,ten,.18)[0]
    print(n,'radial',base)
    for e in [.0005,.001,.005]:
        b=2*e/(1.5*.45*np.sqrt(1-(.1/3)**2))
        print('error',e,'amplitude',b,'conservative DU >=',base-4*(e+2*b)*3/np.pi)
