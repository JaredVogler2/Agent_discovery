"""Integrate synthetic rectangular exposures, then compute conservative lists."""
from math import asin,cos,pi,tau
from cmath import phase
from collections import Counter,defaultdict
import csv,gzip,io
import numpy as np

N=256
orders=range(-4,5)
def dist(z):
    return abs(z-round(z))
def clean_rows(case,alpha=.8):
    x=case['j']/N
    y=case['n']+x
    z=abs(y)
    rho=case['T']/case['d']
    assert abs(rho-1000.5)<.06
    values=[]
    for start,duration,gain in [(0.,1.,case['gain1']),(rho,alpha,case['gain2'])]:
        mid=start+np.arange(N)+duration/2
        w=np.sinc(z*duration)*np.cos(tau*(z*mid+case['phi']))
        w+=case['harm']*np.sinc(2*z*duration)*np.cos(tau*(2*z*mid+case['psi']))
        values.append(.5+gain*w)
    a=np.array(values)
    assert 0<a.min()<a.max()<1
    return a

def identity(a,j,y,rho,alpha=.8):
    F=np.fft.fft(a)/N
    A=F[:,j]
    B=F[:,2*j]
    J=B*A.conj()**2/abs(A)**3
    x=j/N
    u=(alpha*y)%1.
    r=abs(J[1]/J[0]-cos(pi*u)/cos(pi*x))
    p=dist(phase(A[1]/A[0])/tau-y*rho-(u-x)/2)
    assert r<1e-8 and p<1e-8,(j,y,r,p)
    return r,p

def product(A,B,C,e):
    raw=B*A.conjugate()**2*abs(C)**3
    high=(abs(B)+e)*(abs(A)+e)**2*(abs(C)+e)**3
    return raw,max(0,high-abs(raw))+1e-13*high

def lists(rows,eps,alpha=.8):
    F=np.fft.fft(rows)/N
    e=eps+1e-12
    peaks=np.argsort(abs(F[0,1:N//2+1]))+1
    j=peaks[-1]
    if abs(F[0,j])-abs(F[0,peaks[-2]])<=2*e:
        return None,{name:set(orders) for name in methods}
    x=j/N
    A,C=F[:,j]
    B,D=F[:,2*j]
    raw1,err1=product(C,D,A,e)
    raw2,err2=product(A,B,C,e)
    fx=cos(pi*x)
    uncertain=min(abs(A),abs(C))<=e
    if not uncertain:
        radius=(asin(e/abs(A))+asin(e/abs(C)))/tau
        measured=phase(C/A)/tau
    J,P,M=set(),set(),set()
    for n in orders:
        y=n+x
        u=(alpha*y)%1.
        fu=cos(pi*u)
        error=err1*abs(fx)+err2*abs(fu)
        if abs(raw1*fx-raw2*fu)<=error:
            J.add(n)
        if abs(abs(raw1*fx)-abs(raw2*fu))<=error:
            M.add(n)
        if uncertain or dist(measured-(u-x)/2-y*1000.5)<=.06*abs(y)+radius+1e-11:
            P.add(n)
    assert J<=M
    return j,dict(joint=J&P,harmonic=J,phase=P,unsigned=M&P)

def corrupt(a,j):
    for bits in [10,12,16]:
        L=2**bits-1
        yield str(bits),np.rint(a*L)/L,.5/L
    e=.5/4095
    yield 'alternate',a+e*(-1.)**np.arange(N),e
    yield 'sine',a+e*np.sin(tau*2*j*np.arange(N)/N),e

methods=['joint','harmonic','phase','unsigned']
def run():
    stats=defaultdict(Counter)
    max_r=max_p=0.
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(['case','condition','peak']+methods)
    for i,row in enumerate(csv.DictReader(open('inputs.csv'))):
        case={k:float(v) for k,v in row.items()}
        j,n=int(row['j']),int(row['n'])
        a=clean_rows(case)
        r,p=identity(a,j,n+j/N,case['T']/case['d'])
        max_r=max(max_r,r)
        max_p=max(max_p,p)
        for cond,obs,e in corrupt(a,j):
            assert np.max(abs(a-obs))<=e+1e-15
            peak,found=lists(obs,e)
            assert peak in (None,j)
            assert all(n in found[name] for name in methods),(i,cond,n,found)
            w.writerow([i,cond,peak]+[' '.join(map(str,sorted(found[name]))) for name in methods])
            for label in ['all','order'+row['n'],'harm'+row['harm'],'clock'+row['ppm']+'_'+row['shift'],'g1_'+row['gain1']]:
                z=stats[cond,label]
                z['total']+=1
                z['abstain']+=int(peak is None)
                for name in methods:
                    z[name]+=len(found[name])==1
                    z[name+'_sizes']+=len(found[name])
    assert i+1==4032
    with open('lists.csv.gz','wb') as f:
        f.write(gzip.compress(s.getvalue().encode(),mtime=0))
    print('4032 cases, no false exclusions. Identity errors below 1e-8.')
    print('maximum J and phase errors by upper decade',*[int(np.ceil(np.log10(v))) for v in [max_r,max_p]])
    with open('summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        fields=['total','abstain']+methods+[k+'_sizes' for k in methods]
        w.writerow(['condition','subset']+fields)
        for (cond,label),z in stats.items():
            w.writerow([cond,label]+[z[k] for k in fields])
            if label=='all':
                print(cond,*(f'{k}={z[k]}' for k in fields[:6]))
if __name__=='__main__':
    run()
