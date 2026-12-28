"""Post-result top-rank test with a constructive feasibility check."""
import csv,gzip
from collections import Counter
def top(E,A,B,N=300,plus=0,support=(20,130),both=True):
    lo,hi=support
    i=N//10+plus
    j=95*N//100+plus if both else i
    def norm(v):return 10**((v-E-.5)/1000)
    a,b,f,u=map(norm,(A-.5,B-.5,100*lo,100*hi))
    if not both:b=f
    if not (f<=b<=a<=u and f<=1<=u):return False
    if a<=10**.3 or i*(a-1)/N<=.5000001:return False
    # Sorted vector [x, a x (i-1), b x (j-i), f x (N-j)] has mean 1.
    x=N-(i-1)*a-(j-i)*b-(N-j)*f
    return a<=x<=u
out=Counter()
with gzip.open('levels.csv.gz','rt') as f:
    reader=csv.reader(f)
    next(reader)
    for site,stamp,*v in reader:
        if stamp[-4:] not in ('0005','0605','1205','1805'):continue
        v=list(map(int,v))
        if top(*v):
            out[site,'main']+=1
            if top(*v,plus=1) and top(*v,N=3000) and top(*v,support=(0,160)) and top(*v,both=False):
                out[site,'all']+=1
for site in sorted({s for s,k in out}):print(site,out[site,'main'],out[site,'all'])
print('total',*(sum(v for (s,k),v in out.items() if k==mode) for mode in ['main','all']))
