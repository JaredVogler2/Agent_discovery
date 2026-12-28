"""Refine a discrete angular LP and bound its continuous dual discrepancy."""
import numpy as np
import pandas as pd
from scipy.optimize import linprog
import csv,sys
from itertools import combinations
audit=sys.argv[1:]==["audit"]
joint=audit or sys.argv[1:]==["joint"]
faces=(180,225,270,315)

N=131072 if audit else 32768
t=2*np.pi*np.arange(N)/N
A=np.vstack([np.ones(N),np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)])

def solve(face,m,sign):
    # Multiples of 90 degrees in the relative angle are knots, including both kinks.
    def single(n):
        return np.maximum(0,np.cos(t-np.deg2rad(n)))
    cost=sign*(single(face[0])-single(face[1])) if joint else sign*single(face)
    grid=np.arange(0,N,N//256)
    for _ in range(35):
        lp=linprog(cost[grid],A_eq=A[:,grid],b_eq=m,method='highs-ds',
                   options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        assert lp.success,lp.message
        y=lp.eqlin.marginals
        excess=y@A-cost
        curvature=(2 if joint else 1)+np.linalg.norm(y[1:3])+4*np.linalg.norm(y[3:])
        pad=max(0,excess.max())+curvature*(2*np.pi/N)**2/8+1e-11
        lower=y@m-pad
        if lp.fun-lower<(1e-7 if audit else 2e-6):
            assert abs(A[:,grid]@lp.x-m).max()<1e-8
            return lp.fun,lower
        # Add the worst point of every positive local maximum.
        peaks=np.flatnonzero((excess>=np.roll(excess,1))&(excess>=np.roll(excess,-1))&(excess>1e-9))
        grid=np.union1d(grid,peaks)
    raise ValueError('refinement limit')

data=pd.read_csv('panel.csv')
records=[]
for idx,g in data.groupby('idx'):
    if audit and idx!=426960:continue
    if g.waveFlagPrimary.iloc[0]!=1 or not np.all(np.isfinite(g.waveEnergyDensity)&(g.waveEnergyDensity>=0)):continue
    bands=[]
    total=0
    for row in g.itertuples():
        w=row.waveEnergyDensity*row.waveBandwidth/row.waveFrequency
        if row.waveFrequencyFlagPrimary!=1 or w<=0:continue
        total+=w
        x,y,c,s=row.waveA1Value,row.waveB1Value,row.waveA2Value,row.waveB2Value
        m=np.array([1,x,y,c,s])
        if not np.all(abs(m)<=1):continue
        if np.hypot(x,y)>.05 and abs((np.degrees(np.arctan2(y,x))-row.waveMeanDirection+180)%360-180)>1:continue
        M=np.array([[1,x,y],[x,(1+c)/2,s/2],[y,s/2,(1-c)/2]])
        if np.linalg.eigvalsh(M)[0]>1e-6:bands.append((row.bin,w,m))
    if not total or sum(w for j,w,m in bands)<.95*total:continue
    for face in (combinations(faces,2) if joint else faces):
        if audit and face!=(180,225):continue
        aggregate=np.zeros(4)
        for j,w,m in bands:
            if audit and j!=21:continue
            lo,dual=solve(face,m,1)
            neg_hi,neg_bound=solve(face,m,-1)
            result=np.array([dual,lo,-neg_hi,-neg_bound])
            aggregate+=w*result
            records.append([idx,face,j,*result])
        if audit:
            print(idx,face,21,*["%.10f"%v for v in result])
            sys.exit(0)
        aggregate/=sum(w for j,w,m in bands)
        if joint:face=" ".join(map(str,face))
        print(idx,face,len(bands),*['%.9f'%v for v in aggregate],flush=True)
if joint:sys.exit(0)
assert records
with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['idx','face','bin','low_dual','low_grid','high_grid','high_dual'])
    for i,a,b,*v in records:
        out.writerow([i,a,b,*['%.10f'%x for x in v]])
