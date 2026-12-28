"""Reconstruct field records and check universal triples by Lipschitz cones."""
import csv,gzip
from collections import defaultdict,Counter
from fractions import Fraction
from statistics import mean

def read(name):
    with open(name+'.csv') as f:
        return {(r['station'],r['date']):r for r in csv.DictReader(f)
                if r.get('setting','primary')=='primary' and r['station'].startswith('US')}
profiles=read('profiles')
results=read('results')
solved=read('independent')
assert len(profiles)==180
counts=Counter()
for raw in gzip.open('raw.txt.gz','rt').read().split('#')[1:]:
    h,*records=raw.splitlines()
    station,y,m,d,hour,_,n=h.split()[:7]
    assert hour=='00' and len(records)==int(n)
    key=station,'-'.join([y,m,d])
    row=profiles.pop(key)
    obs=defaultdict(list)
    for s in records:
        z,t=int(s[16:21]),int(s[22:27])
        if min(z,t)>-8888:obs[z].append(Fraction(10*t))
    assert len(obs)==int(row['heights'])
    heights=sorted(obs)
    if min(obs)>6000 or max(obs)<22000:
        assert row['status']=='unbracketed'
        counts['unbracketed']+=1
        continue
    gap=max(b-a for a,b in zip(heights,heights[1:]) if max(6000,a)<min(b,22000))
    assert gap==int(row['gap_m'])
    if gap>3500:
        assert row['status']=='large_gap'
        counts['large_gap']+=1
        continue
    t=[]
    for z in range(6000,22001,250):
        a=max(x for x in heights if x<=z)
        b=min(x for x in heights if x>=z)
        u,v=mean(obs[a]),mean(obs[b])
        t.append(round(u if a==b else u+(v-u)*(z-a)/(b-a)))
    assert t==list(map(int,row['grid_centi_C'].split()))
    r=results.pop(key)
    s=solved.pop(key)
    label=['infeasible','no_double','double','ambiguous'][2*int(s['possible_double'])+int(s['possible_no_double'])]
    assert r['status']==label
    counts[label]+=1
    anchors=range(0,65,2)
    L=[max(t[j]-10-350*abs(i-j) for j in anchors) for i in range(65)]
    U=[min(t[j]+10+350*abs(i-j) for j in anchors) for i in range(65)]
    assert any(l>u for l,u in zip(L,U))==(label=='infeasible')
    if label=='infeasible':continue
    def peak(i,j):return min(U[i]-L[j],350*abs(i-j))
    P=[i for i in range(57) if all(peak(i,i+k)<=50*k for k in range(1,9))]
    R=[i for i in range(57) if all(peak(i+k,i)<-75*k for k in range(1,5))]
    fixed=bool(P and any(P[0]<x<P[-1] for x in R))
    assert int(r['fixed'])==fixed
    counts['fixed']+=fixed
assert not profiles and not results and not solved
print(sorted(counts.items()))
