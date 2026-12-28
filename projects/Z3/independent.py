"""Directly bound energy outside the target and verify matching sorted witnesses."""
import csv,gzip
from collections import defaultdict
t=10**.3
sites=defaultdict(list)
def prove(E,A,B,N=300,plus=0,support=(20,130),both=True):
    floor,top=support
    def ratio(v):return 10**((v-E+.5)/1000)
    if E-.5<100*floor or E-.5>100*top:return False
    U=ratio(100*top)
    i=N//10+plus
    j=95*N//100+plus if both else N+1
    a=min(t,U,ratio(A+.5))
    b=min(a,ratio(B+.5)) if both else a
    if a<ratio(A-.5) or (both and b<ratio(B-.5)):return False
    if b<ratio(100*floor) or U<t:return False
    rest=(i-2)*t+(j-i)*a+(N-j+1)*b
    first=N-rest
    return t<first<=U and (first-1)/N>.5000001
with gzip.open('levels.csv.gz','rt') as f:
    reader=csv.reader(f)
    next(reader)
    for site,stamp,*values in reader:
        if stamp[-4:] not in ('0005','0605','1205','1805'):continue
        v=list(map(int,values))
        primary=prove(*v)
        allfive=primary and prove(*v,plus=1) and prove(*v,N=3000) and prove(*v,support=(0,160)) and prove(*v,both=False)
        sites[site].append((stamp[:8],primary,allfive))
for site,data in sorted(sites.items()):
    print(site,len(data),*(v for k in (1,2) for v in
         (sum(r[k] for r in data),len({r[0] for r in data if r[k]}))))
