"""Check all archived field bounds using just witnesses and input records."""
from fractions import Fraction as Q
from datetime import datetime
from itertools import permutations
from collections import defaultdict
import csv,re

def rows(name):
    with open(name+'.csv') as f:
        yield from csv.DictReader(f)

def key(x):
    return x['site'],x['year'],x['scenario']

obs={(v['site'],v['time']):(Q(v['flow']),100*Q(v['stage'])) for v in rows('observations')}
groups=defaultdict(list)
for x in rows('witnesses'):
    assert len(groups[key(x)])==int(x['index'])
    groups[key(x)].append(x)

def check_cycle(seq,mixed):
    weight=spatial=time=0
    path=[]
    for e in seq.split():
        l,kind,r=re.fullmatch(r'(\d+)([qt])(\d+)',e).groups()
        i,j=int(l),int(r)
        path.append((i,j))
        dt=abs(t[i]-t[j])
        if kind=='q':
            assert b[j]<=a[i]
            weight+=L[j]-U[i]
            spatial+=dt
        else:
            assert abs(i-j)==1
            time+=dt
    assert all(v==w for (_,v),(w,_) in zip(path,path[1:]+path[:1]))
    if mixed:
        assert spatial>time and weight-F*time==R*(spatial-time)
    else:
        assert time>0 and weight==C*time

total=0
for w in rows('windows'):
    if w['status']!='eligible':continue
    total+=1
    data=groups.pop(key(w))
    n=int(w['n'])
    assert n==len(data)
    F,C,R=(Q(w[k])/864 for k in 'FCR')
    assert 0<=R<=F<=C
    a,b,L,U=([Q(v[k]) for v in data] for k in ('a','b','L','U'))
    t=[int(datetime.fromisoformat(v['time']).timestamp()) for v in data]
    p,h={'exact':(0,0),'wide':(10,5),'main':(5,2),'quality':(5,2)}[w['scenario']]
    for i,v in enumerate(data):
        q,y=obs[w['site'],v['time']]
        assert (a[i],b[i],L[i],U[i])==(q*(100-p)/100,q*(100+p)/100,y-h,y+h)
    if F:
        i,j=map(int,w['pair'].split())
        assert b[i]<=a[j] and L[i]-U[j]==F*abs(t[i]-t[j])
    if C:check_cycle(w['cycle_C'],False)
    if R:check_cycle(w['cycle_R'],True)
    for label,f,s in [('free',F,0),('common',0,C),('mixed',R,F-R)]:
        q,y,z=([Q(v[label+'_'+k]) for v in data] for k in 'qhz')
        for i in range(n):
            assert a[i]<=q[i]<=b[i] and L[i]<=y[i]<=U[i]
            if i:assert abs(z[i]-z[i-1])<=s*(t[i]-t[i-1])
        res=[u-v for u,v in zip(y,z)]
        if not f:
            assert all(res[i]<=res[j] for i,j in permutations(range(n),2) if q[i]<=q[j])
        else:
            assert all(res[i]-res[j]<=f*abs(t[i]-t[j]) for i,j in permutations(range(n),2) if q[i]<=q[j] and res[i]>res[j])
assert not groups
print('validated windows',total)

