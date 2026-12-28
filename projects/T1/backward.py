"""Backward truncated variation and forward minimum prefix exceptions."""
import numpy as np
import csv
with open('city.csv') as f:
    city=list(csv.DictReader(f))
total=sum(int(r['starts'])+int(r['returns']) for r in city)
data=np.loadtxt('net.csv',skiprows=1,delimiter=',',dtype=np.int64)
capacity=data[:,1]
deltas=data[:,2:]
assert len(city)==deltas.shape[1]==720
assert all(int(r['kept_returns'])-int(r['kept_starts'])==v for r,v in zip(city,deltas.sum(axis=0)))
paths=np.c_[np.zeros(len(data),dtype=np.int64),deltas.cumsum(axis=1)].T.copy()
def directional(s,c):
    table=np.zeros((721,721),dtype=np.int64)
    for b in range(1,721):
        best=s[b].copy()
        cost=np.zeros_like(best)
        for a in range(b-1,-1,-1):
            cost=np.maximum(cost,best-s[a]-c)
            best=np.maximum(best,s[a]+cost)
            table[a,b]=cost.sum()
    return table
def test(c):
    p=directional(paths,c)
    l=directional(-paths,c)
    for fleet in range(4):
        handling=np.zeros(721,dtype=np.int64)
        joint=handling.copy()
        for b in range(1,721):
            limit=120*fleet*np.arange(b,0,-1)
            u=p[:b,b]
            v=l[:b,b]
            h=np.maximum(0,u+v-limit)
            j=np.maximum(h,np.maximum(u,v)-(limit+20*fleet)//2)
            handling[b]=max(handling[:b]+h)
            joint[b]=max(joint[:b]+j)
        print(fleet,handling[-1],joint[-1],joint[-1]>total//1000)
print(len(data),total,total//1000)
for c in (capacity,(5*capacity+3)//4,2*capacity):
    test(c)

