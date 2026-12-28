"""Outer approximation for all x in the registered continuous frequency domain."""
import csv,io,gzip
from math import sin,cos,pi,asin,sqrt,tau
from cmath import phase
from collections import Counter,defaultdict
import numpy as np
import experiment as grid

N=512
DOMAIN=((.06,.23),(.27,.31),(.36,.44))
RMS=sqrt((N*N-1)/12)
GRAM=sqrt(1-4/(N*sin(pi*.06)))
indices=np.arange(N)-(N-1)/2

def columns(t):
    z=np.exp((1j*tau*t)*indices)
    return np.stack([np.ones_like(z),z,z.conj(),z*z,(z*z).conj()],axis=1)

def fit(X,observations):
    # Normal equations are well conditioned on the guarded bands.
    coeff=np.linalg.solve(X.conj().T@X, X.conj().T@observations.T)
    residual=X@coeff-observations.T
    return coeff,np.sqrt(np.mean(abs(residual)**2,axis=0))

def possible(t,h,F,E):
    A,C=F[1]
    B,D=F[3]
    e,g=E
    base=D*C.conjugate()**2*abs(A)**3
    other=B*A.conjugate()**2*abs(C)**3
    high1=(abs(D)+g)*(abs(C)+g)**2*(abs(A)+e)**3
    high2=(abs(B)+e)*(abs(A)+e)**2*(abs(C)+g)**3
    fx=cos(pi*t)
    err1=high1*(abs(fx)+pi*h)-abs(base*fx)
    use_phase=abs(A)>e and abs(C)>g
    if use_phase:
        radius=(asin(e/abs(A))+asin(g/abs(C)))/tau
        measured=phase(C/A)/tau
    for n in grid.orders:
        y=n+t
        u=(.8*y)%1
        fu=cos(pi*u)
        err2=high2*(abs(fu)+.8*pi*h)-abs(other*fu)
        if abs(base*fx-other*fu)>err1+err2+1e-12*(high1+high2):
            continue
        if use_phase:
            gap=grid.dist(measured-(u-t)/2-1000.5*y)
            if gap>.06*(abs(y)+h)+1000.4*h+radius+1e-10:
                continue
        yield n

def certify(obs,eps):
    e=eps+1e-11
    spec=abs(np.fft.rfft(obs)[:,1:]/N)
    M=spec.max(axis=1)
    if M[0]<=10*e:
        return 0,0,[(n,l,r) for n in grid.orders for l,r in DOMAIN]
    t0=(spec[0].argmax()+1)/N
    speed=4*pi*1.8*RMS*(M+e)/.60
    todo=[(max(l,t0-1/N),min(r,t0+1/N)) for l,r in DOMAIN if l<=t0+1/N and r>=t0-1/N]
    checked=terminal=0
    hits=[]
    while todo:
        l,r=todo.pop()
        checked+=1
        t=(l+r)/2
        h=(r-l)/2+1e-15
        F,resid=fit(columns(t),obs)
        delta=e+h*speed
        if np.any(resid>delta):
            continue
        if h>1/(N*16384)+2e-15 and h*speed.max()>eps/4:
            todo.extend(((l,t),(t,r)))
            continue
        terminal+=1
        hits.extend((n,l,r) for n in possible(t,h,F,delta/GRAM+1e-12))
    return checked,terminal,hits

def run():
    grid.N=N
    stats=defaultdict(Counter)
    records=io.StringIO()
    out=csv.writer(records,lineterminator='\n')
    out.writerow(['case','bits','visited','terminal','rounded_grid_list','hulls'])
    with open('continuous.csv') as f:
        cases=list(csv.DictReader(f))
    assert len(cases)==1152
    for i,row in enumerate(cases):
        case={k:float(v) for k,v in row.items()}
        n=int(row['n'])
        x=case['x']
        clean=grid.clean_rows(dict(case,j=x*N))
        for bits in (12,16):
            L=2**bits-1
            obs=np.rint(clean*L)/L
            eps=.5/L
            assert np.max(abs(obs-clean))<=eps+1e-15
            visited,terminal,hits=certify(obs,eps)
            assert any(m==n and l<=x<=r for m,l,r in hits),(i,bits,hits)
            _,snap=grid.lists(obs,eps)
            rounded=snap['joint']
            hulls={}
            for m,l,r in hits:
                low,high=hulls.get(m,(l,r))
                hulls[m]=(min(low,l),max(high,r))
            out.writerow([i,bits,visited,terminal,' '.join(map(str,sorted(rounded))),
                          ' '.join(f'{m}:{a:.15g}:{b:.15g}' for m,(a,b) in sorted(hulls.items()))])
            for label in ('all','order'+str(n),'harm'+row['harm']):
                z=stats[bits,label]
                z['total']+=1
                z['singleton']+=len(hulls)==1
                z['abstain']+=visited==0
                z['rounded_loss']+=n not in rounded
                z['rounded_singleton']+=len(rounded)==1
                z['rounded_wrong_singleton']+=len(rounded)==1 and n not in rounded
                z['boxes']+=visited
                z['terminal']+=terminal
                width=hulls[n][1]-hulls[n][0]
                z['true_order_width_sum']+=width
                z['max_width']=max(width,z['max_width'])
    with open('hulls.csv.gz','wb') as f:
        f.write(gzip.compress(records.getvalue().encode(),mtime=0))
    fields=list(stats[12,'all'])
    with open('continuous_summary.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['bits','subset']+fields)
        for (bits,label),z in stats.items():
            out.writerow([bits,label]+[z[k] for k in fields])
            if label=='all':
                print(bits,' '.join(f'{k}={z[k]}' for k in fields))
    print('Verified true order and unrounded frequency in each retained interval union.')
if __name__=='__main__':
    run()
