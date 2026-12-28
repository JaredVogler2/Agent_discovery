"""Sufficient connectivity check using annual knot boxes and integer arithmetic."""
from collections import defaultdict
from math import lcm
from pathlib import Path
from hashlib import sha256

def annual(name):
    f=Path('inputs')/name
    assert sha256(f.read_bytes()).hexdigest()+' '+name in Path('curves.sha256').read_text().splitlines()
    values=sorted(tuple(map(int,l.split(',')[:3])) for l in f.read_text().splitlines() if l and l[0]!='#')
    scale=lcm(*(b[0]-a[0] for a,b in zip(values,values[1:])))
    out={}
    for (t,x,y),(u,z,w) in zip(values,values[1:]):
        for i in range(max(500,t),min(12501,u)):
            out[i]=tuple(((u-i)*a+(i-t)*b)*(scale//(u-t)) for a,b in [(x,z),(y,w)])
    assert len(out)==12001
    return out,scale

A,d=annual('intcal20.14c')
B,e=annual('marine20.14c')
events=defaultdict(list)
for t,(x,y) in A.items():
    if t>500:
        z,w=A[t-1]
        assert abs(x-z)<=y+w+40*d
    events[x-y-20*d].append(t)
    events[x+y+20*d].append(-t)

def connected(active):
    spans=sorted((m-r-20*e,m+r+20*e) for m,r in map(B.get,active))
    if not spans:return True
    right=spans[0][1]
    for lo,hi in spans[1:]:
        if lo>right:return False
        right=max(right,hi)
    return True
keys=sorted(events)
active=set()
failed=[]
checked=0
for i,k in enumerate(keys):
    active.update(t for t in events[k] if t>0)
    if 600*d<=k<=11500*d:
        checked+=1
        if not connected(active):failed.append((k,k))
    active.difference_update(-t for t in events[k] if t<0)
    if i+1<len(keys) and keys[i+1]>600*d and k<11500*d:
        checked+=1
        if not connected(active):failed.append((k,keys[i+1]))
assert not active
print('scale',d,'cases',checked,'inconclusive',len(failed))
print('first gaps',failed[:12])

assert not failed
