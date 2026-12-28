"""Frequency in cycles per segment. Periodic Hann on an unpadded grid."""
from pathlib import Path
from math import pi,sin,cos,sqrt,asin
import csv
from itertools import product

ROOT=Path(__file__).resolve().parent
SIZES=(32,64,128,256,512)
SETTINGS=(('primary','hann_periodic',8),('symmetric','hann_symmetric',8),
          ('short','hann_periodic',7),('box','boxcar',8))

def signals(N):
    low=((1,1/(4*N)),(4,1/(2*N)))
    return {'A':((.75,1),(4,.9)),'B':((1.25,1),(4,1)),
            'C':low+((N/2-.5,1),),'control':low}

def save(name,fields,rows):
    with (ROOT/name).open('w') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def records():
    for N in SIZES:
        for label,tones in signals(N).items():
            for indices in product(range(8),repeat=len(tones)):
                yield N,label,' '.join(str(u) for u,_ in tones),' '.join(str(a) for _,a in tones),' '.join(map(str,indices))

def transfer(N,u,k=1):
    assert 0<=u<=N/2 and 0<k<N/2
    if int(u)==u:
        response={0:1,1:.25,N-1:.25}
        raw=sum(response.get((u+j)%N,0) for j in (-k,k))
        return raw,raw if u else 0
    alpha=pi/N
    A=sin(alpha)**2
    y=alpha*u
    def a(x):
        return -2*A*cos(x)/(sin(x)*(sin(x)**2-A))
    h=[a(y+alpha*j) for j in (-k,k)]
    norm=sin(pi*(u-int(u)))**2/(4*N**2)
    raw=norm*sum(t*t for t in h)
    adj=norm*sum((t+cos(y)/sin(y))**2+1 for t in h) if k==1 else raw
    return raw,adj

def polynomial(N):
    A=sin(pi/N)**2
    B=sin(2*pi/N)**2
    return A,B,(1-4*A+2*B),(3*A-3*B+2*A*B),-A*B

def delta(N,u):
    if int(u)==u:
        return 0 if u else -.5
    A,B,a,b,c=polynomial(N)
    s=sin(pi*u/N)**2
    return sin(pi*(u-int(u)))**2*(a*s*s+b*s+c)/(2*N**2*s*(s-A)*(s-B))

def root(N):
    A,B,a,b,c=polynomial(N)
    return N*asin(sqrt((-b+sqrt(b*b-4*a*c))/(2*a)))/pi

if __name__=='__main__':
    save('raw.csv','N label cycles amplitudes phase_indices',records())
