"""Exact integer T1 interval certificates with NumPy arrays."""
import csv
from itertools import product
import numpy as np

def sweep(x,c):
    # Starting with zero inventory, minimum necessary pickups
    n,m=x.shape
    total=np.zeros((n+1,n+1),dtype=np.int64)
    inv=np.zeros((n,m),dtype=np.int64)
    for b,row in enumerate(x,1):
        inv[:b]+=row
        total[:b,b]=total[:b,b-1]+np.maximum(0,inv[:b]-c).sum(axis=1)
        np.clip(inv[:b],0,c,out=inv[:b])
    return total

def solve(cuts):
    n=len(cuts)
    values=np.zeros(n,dtype=np.int64)
    prev=[0]
    for b in range(1,n):
        candidates=values[:b]+cuts[:b,b]
        a=candidates.argmax()
        prev.append(a)
        values[b]=candidates[a]
    # Prefix differences meet every interval constraint
    assert np.all(np.triu(values[None,:]-values[:,None]-cuts)>=0)
    witness=[]
    b=n-1
    while b>0:
        a=prev[b]
        if cuts[a,b]:witness.append((a,b))
        b=a
    assert sum(cuts[a,b] for a,b in witness)==values[-1]
    return values[-1],witness[::-1]

def test():
    for c in (1,2):
        histories=list(product(range(c+1),repeat=4))
        for seq in product(range(-3,4),repeat=3):
            x=np.array(seq)[:,None]
            values=[[sum(max(0,sign*(a+d-b)) for a,d,b in zip(h,seq,h[1:]))
                     for h in histories] for sign in (1,-1)]
            assert [min(v) for v in values]==[sweep(sign*x,c)[0,3] for sign in (1,-1)]
    assert not sweep(np.zeros((20,5),dtype=int),3).any()
    print('Exhaustive directional and zero controls pass')

def write(name,head,rows):
    with open(name+'.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([head.split()]+rows)

def study():
    net=np.loadtxt('net.csv',delimiter=',',skiprows=1,dtype=np.int64)
    city=np.loadtxt('city.csv',delimiter=',',skiprows=1,dtype=np.int64)
    x=net[:,2:].T
    assert np.array_equal(x.sum(axis=1),city[:,4]-city[:,3])
    endpoints=city[:,1:3].sum()
    budgets=[endpoints*k//10000 for k in [0,5,10,50,100]]
    print('stations, docks, total starts returns kept starts returns, budget units')
    print(len(net),net[:,1].sum(),*city[:,1:].sum(axis=0),budgets)
    t=np.arange(721)
    duration=np.maximum(0,t[None,:]-t[:,None])
    records=[]
    minima=[]
    witness=[]
    order={}
    for scale in (100,125,200):
        c=(net[:,1]*scale+99)//100
        p=sweep(x,c)
        l=sweep(-x,c)
        for tau,q in (product((15,30,60),(10,20,40)) if scale==100 else [(30,20)]):
            estimates=[]
            for f in range(21):
                H=duration*f*(3600//tau)
                base=np.maximum(0,p+l-H)
                cuts=np.maximum(base,np.maximum(p,l)-(H+f*q)//2)
                val,windows=solve(cuts)
                handling,_=solve(base)
                assert val>=handling and (not estimates or val<=estimates[-1])
                for (s,u,r,g),v in order.items():
                    if s<=scale and u>=tau and r<=q and g==f:assert v>=val
                    if s>=scale and u<=tau and r>=q and g==f:assert v<=val
                order[scale,tau,q,f]=val
                estimates.append(val)
                records.append([scale,tau,q,f,cuts[0,-1],cuts.max(),handling,val,len(windows)])
                if (scale,tau,q,f)==(100,30,20,1):
                    for a,b in windows:
                        witness.append([a,b,p[a,b],l[a,b],H[a,b],base[a,b],cuts[a,b]])
                    print('primary',records[-1])
                if val==0:break
            row=[scale,tau,q]+[next((i for i,v in enumerate(estimates) if v<=d),'>20') for d in budgets]
            minima.append(row)
            print(*row)
    write('certificates','capacity_pct seconds load fleet month single handling combined windows',records)
    write('minima','capacity_pct seconds load b0 b5 b10 b50 b100',minima)
    write('witness','start end pickups deliveries handling_limit handling combined',witness)

if __name__=='__main__':
    test()
    study()
