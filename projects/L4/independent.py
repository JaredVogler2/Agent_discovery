"""Independent capped-speed check by bounded dynamic programming over sectors."""
import gzip,csv,cmath,math
from collections import defaultdict,Counter
data=defaultdict(list)
with gzip.open('inputs/raw.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        data[r['site'],r['stamp'][:10]].append((int(r['degree']),int(r['speed'])))
def mode(a):
    c=Counter(int((d+22.5)//45)%8 for d,s in a)
    return min(range(8),key=lambda i:(-c[i],i)),c
def resultant(a):
    return sum(cmath.rect(s,math.radians(d)) for d,s in a)
def maximum(n,m,c,theta):
    scores=[30*max(0,math.cos(max(0,abs(math.remainder(theta-i*math.pi/4,2*math.pi))-math.pi/8))) for i in range(8)]
    best=-math.inf
    for add in range(n+1):
        q=c[m]+add
        left=n-add
        caps=[(q-c[i]-(i<m),scores[i]) for i in range(8) if i!=m]
        if min(caps)[0]<0 or sum(k for k,_ in caps)<left:continue
        dp=[add*scores[m]]+[-math.inf]*left
        for cap,v in caps:
            dp=[max(dp[j-k]+k*v for k in range(min(j,cap)+1)) for j in range(left+1)]
        best=max(best,dp[-1])
    assert best>=0
    return best

stats=Counter()
for key,a in data.items():
    b=[z for z in a if z[1]>30]
    n=len(a)-len(b)
    if len(a)<16 or len(b)<6 or not n:continue
    u,v=resultant(a),resultant(b)
    if min(abs(u),abs(v))<1e-8:continue
    m,_=mode(a)
    w,c=mode(b)
    stats['days']+=1
    stats['mode changes']+=int(w!=m)
    angle=abs(cmath.phase(u/v))
    stats['large turns']+=int(angle>math.pi/4+1e-10)
    threshold=abs(v)/math.sqrt(2)
    if n*30>threshold+1e-7:
        stats['possible']+=1
        sup=max(maximum(n,m,c,cmath.phase(v)+sign*3*math.pi/4) for sign in (-1,1))
        if sup<threshold-1e-7:
            assert angle<=math.pi/4+1e-10
            stats['excluded']+=1
print(sorted(stats.items()))
