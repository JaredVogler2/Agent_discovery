"""Post-result rational audit of the realized three-month obstruction."""
from fractions import Fraction as F
from prepare import hourly,hour,read
from collections import defaultdict,Counter

def fixed(v):
    q=F(v)*1000
    assert q.denominator==1
    return int(q)

pre=defaultdict(Counter)
post=defaultdict(Counter)
seen=defaultdict(set)
for p,e,u,t,h,g,q in hourly():
    if p!='6004' or float(h or 0)!=1:continue
    i=hour(t)
    seen[u].add(i)
    if not g or not q or i-1 not in seen[u] or i-2 not in seen[u]:continue
    x,y=fixed(g),fixed(q)
    if min(x,y)<=0:continue
    a=pre[u] if t<'202201' else post[t[:6],u]
    a.update(n=1,x=x,y=y,xy=x*y,xx=x*x)
slope={}
for u,a in pre.items():
    slope[u]=F(a['xy']*a['n']-a['x']*a['y'],a['xx']*a['n']-a['x']**2)
    assert 5<=slope[u]<=12

months={}
for row in read('bounds'):
    if row['plant']!='6004' or row['screen']!='qualified':continue
    t=row['ym']
    a,b=post[t,'1'],post[t,'2']
    heat=F(a['y']+b['y'],1000)
    target=heat-(a['x']*slope['1']+b['x']*slope['2'])/1000
    months[t]=(a['n'],b['n'],target,heat)
coef={'202203':-35502,'202406':46051,'202407':10174}
def combine(j):
    return sum(mult*months[t][j] for t,mult in coef.items())
assert combine(0)==combine(1)==0
tau=combine(2)/sum(abs(mult)*months[t][3] for t,mult in coef.items())
assert tau>0
for t in coef:
    n,m,R,H=months[t]
    print(t,n,m,float(R),float(H))
a,b,R,H=months['202203']
c,d,S,G=months['202406']
# The first equation overpredicts, the second underpredicts.
x=(d*(R+tau*H)-b*(S-tau*G))/(a*d-b*c)
y=(a*(S-tau*G)-c*(R+tau*H))/(a*d-b*c)
assert 760<x<770 and 840<y<860
assert len(months)==19
assert max(abs(i*x+j*y-r)/h for i,j,r,h in months.values())==tau
print('exact minimum',tau,'approximation',float(tau))
print('residual witness',float(x),float(y))
