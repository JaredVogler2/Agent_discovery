"""Explicit zero-pressure control. No transfer ratio."""
from study import angle,line,cases,m,np

count=0
for degrees in cases()[0]:
    phi=m.radians(degrees)
    for j in (0,1):
        r=-np.exp((2*j-1)*1j*phi)
        for sig in (1,-1):
            a=list(line(phi,r,sig*.8))
            assert abs(a[j])<1e-14
            a[j]=0j
            for g in cases()[1]:
                b=line(phi,m.sqrt(1-g)*r,sig*1.1)
                expected=m.asin(abs(b[j])/np.linalg.norm(b))
                assert abs(angle(a,b)-expected)<1e-12
                count+=1
print(count,'exact single-port zeros checked')
