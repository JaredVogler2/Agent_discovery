"""High precision design check, independent cosine equation for discontinuous profiles."""
from mpmath import mp
import numpy as np
from scipy.optimize import linprog
mp.dps=60
M=mp.mpf
G=mp.log(M('303.15')/M('293.15'))/2
C=1200/mp.log(2)
H=C*4/(3*mp.pi)*mp.exp(-2*G)/(1+4*G/(3*mp.pi))
lengths=list(range(180,601,60))
bins=list(range(80,450))
B=[M('.1')+C*mp.log((L-5)/(M(L-5)-M('.2'))) for L in lengths]
def charge(L,a):
    if a+1>=L-5:return M(0)
    left=mp.pi*a/(a+mp.exp(G)*(L+5-a))-G
    right=mp.pi*(a+1)/(L-5)+G
    return H*G*max(0,min(mp.sin(left),mp.sin(right)))**3
P=[[charge(L,a) for L in lengths] for a in bins]
S=np.array(P,float)-2*np.array(B,float)
fit=linprog([0]*8+[-1],A_ub=np.column_stack((-S,np.ones(len(bins)))),
            b_ub=np.zeros(len(bins)),A_eq=[[1]*8+[0]],b_eq=[1],method='highs-ipm')
assert fit.success
ticks=np.floor(fit.x[:-1]*10000).astype(int)
ticks[np.argmax(fit.x[:-1])]+=10000-sum(ticks)
w=[M(int(v))/10000 for v in ticks]
margin=min(mp.fdot(w,row)-2*mp.fdot(w,B) for row in P)
print('ticks',*ticks,'margin',mp.nstr(margin,22))
# Phase theta=omega times total travel time. Divide through by the mean impedance.
q=float(mp.tanh(G/2))
jumps=np.arange(80,451)[:,None]
best=np.full((371,8),np.inf)
for shift in (-5,0,5):
    end=np.array(lengths)+shift
    hot=np.minimum(jumps,end)*float(mp.exp(-G))
    cold=np.maximum(end-jumps,0)
    diff=(hot-cold)/(hot+cold)
    def phase(k):
        lo,hi=k*np.pi/2-.05,k*np.pi/2+.05
        for _ in range(52):
            m=(lo+hi)/2
            left=(np.cos(m)-q*np.cos(diff*m))*(2-k)>0
            lo,hi=np.where(left,m,lo),np.where(left,hi,m)
        return (lo+hi)/2
    I=1200*np.log2(phase(3)/(3*phase(1)))
    if shift==0:nominal=I.copy()
    best=np.minimum(I,best)
    assert np.min(I[:-1]-np.array(P,float))>=-1e-7
print('minimum weighted jump margin',round(min((best-2*np.array(B,float))@np.array(w,float)),8))
print('single length endpoint overlap',*(np.min(nominal[[0,-1]],axis=0)<=2*np.array(B,float)))

