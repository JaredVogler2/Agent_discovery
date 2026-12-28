"""Heuristic only. No DU inequality relies on LP optimality."""
from geometry import F,Q,envelope,centers,np
from scipy.optimize import linprog
import csv

# Coefficients of int r f(r) dr, in units 1/600.
mass=np.arange(121)*6
mass[0]=1
mass[-1]=359
ref=[F(120-i,120) for i in range(121)]
assert sum(int(w)*v for w,v in zip(mass,ref))==14400

def fixed_indices(tag):
    return sorted({120}|{j*10//Q+k for j in centers[tag] for k in [-1,0,1]})

def verify(f,tag,mono):
    assert len(f)==121 and min(f)>=0
    assert all(f[j]==ref[j] for j in fixed_indices(tag))
    assert all(-F(18,1000)<=v-u<=(0 if mono else F(18,1000)) for u,v in zip(f,f[1:]))
    assert sum(int(w)*v for w,v in zip(mass,f))==14400

def rationalize(u,tag,mono):
    f=[F(round(float(a)*10**12),10**12) for a in u]
    for j in fixed_indices(tag):
        f[j]=ref[j]
    f=[(999999*v+t)/1000000 for v,t in zip(f,ref)]
    j=max(set(range(121))-set(fixed_indices(tag)))
    f[j]+=(14400-sum(int(w)*v for w,v in zip(mass,f)))/int(mass[j])
    verify(f,tag,mono)
    return f

def matrix(n):
    u=(np.arange(n//2)+.5)*12/n
    P=np.zeros((len(u)**2,121))
    for x in (u,12-u):
        for y in (u,12-u):
            k=np.minimum(120,np.hypot(x[:,None],y[None,:]).ravel()*10)
            i=np.floor(k).astype(int)
            P[np.arange(len(i)),i]+=1-(k-i)
            P[np.arange(len(i)),np.minimum(i+1,120)]+=k-i
    return P

def optimize(P,tag,mono):
    D=np.diff(np.eye(121),axis=0)
    A=np.vstack((D,-D))
    b=np.repeat([0 if mono else .018,.018],120)
    fixed=fixed_indices(tag)
    bounds=[(float(v),float(v)) if j in fixed else (0,None) for j,v in enumerate(ref)]
    rng=np.random.default_rng(91463)
    seeds=[np.array(ref,float),envelope(tag,mono=mono)[::Q//10]/1e8]
    seeds.extend(np.array(ref,float)+rng.normal(0,.25,121) for _ in range(10))
    best=np.inf
    k=len(P)//4
    for u in seeds:
        for it in range(20):
            dry=np.argsort(P@u,kind='stable')[:k]
            result=linprog(P[dry].mean(axis=0),A,b,mass[None,:],[14400],bounds)
            assert result.success
            x=result.x
            score=np.partition(P@x,k-1)[:k].mean()/(np.pi/3)
            if score<best:
                best=score
                optimum=x.copy()
            if np.max(abs(x-u))<1e-10:
                break
            u=x
    return rationalize(optimum,tag,mono)

if __name__=='__main__':
    P=matrix(96)
    cases=[('R4',False),('R2',False),('R4',True)]
    with open('witnesses.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow(['tenths_m','R4','R2','R4mono'])
        out.writerows(zip(range(121),*(optimize(P,*args) for args in cases)))
