"""Frequency-grid comparisons and high-precision approach to the limiting ratio."""
from math import sin,cos,tan,pi
from mpmath import mp
from models import save,transfer

mp.dps=85

def near(N,m):
    a=mp.pi/N
    u=mp.mpf(N)/2-mp.mpf(2)**(-m)
    def D(v):
        return mp.expm1(2j*mp.pi*v)/mp.expm1(2j*a*v)
    def hann(v):
        return (2*D(v)-D(v-1)-D(v+1))/4
    raw=sum(abs(hann(u+j))**2 for j in (-1,1))
    adj=sum(abs(hann(u+j)+D(u)/4)**2 for j in (-1,1))
    ratio=adj/raw
    A=mp.sin(a)**2
    def coeff(z):
        return -2*A*mp.cot(z)/(mp.sin(z)**2-A)
    c=[coeff(a*(u+j)) for j in (-1,1)]
    predicted=sum((v+mp.cot(u*a))**2+1 for v in c)/sum(v*v for v in c)
    err=abs(predicted/ratio-1)
    U=1+mp.cos(2*a)**2/(4*A**2*mp.tan(a)**2)
    assert err<mp.mpf('1e-30') and ratio<U
    if m==40:
        assert 1-ratio/U<mp.mpf('1e-10')
    return ratio,U,1-ratio/U,err

if __name__=='__main__':
    grid=[]
    details=[]
    gaps=[]
    errors=[]
    for N in [*range(16,129,2),256,512,1024]:
        a=pi/N
        U=1+cos(2*a)**2/(4*sin(a)**4*tan(a)**2)
        ratios=[]
        for j in range(1,8*N):
            if j%16:
                raw,adj=transfer(N,j/16)
                ratios.append((adj/raw,j))
        peak,j=max(ratios)
        assert peak<U
        grid.append([N,len(ratios),U,peak,j])
        for m in (2,4,8,12,16,20,24,32,40):
            vals=near(N,m)
            details.append((N,m,*(mp.nstr(z,40) for z in vals)))
            if m==40:
                gaps.append(vals[2])
            errors.append(vals[3])
    save('global.csv','N probes U max_ratio argmax_x16',grid)
    save('near.csv','N m ratio U relative_gap relative_error',details)
    print(sum(r[1] for r in grid),len(details),mp.nstr(max(gaps),10),mp.nstr(max(errors),10))
