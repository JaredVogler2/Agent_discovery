"""Position residualization and a common-mass LP for the last grid."""
import numpy as np
from scipy.optimize import linprog

N=120
h=.0025
g=9.81
t=h*np.arange(N+3)
phi=10*np.pi*t
s,c=np.sin(phi),np.cos(phi)
nuisance=np.column_stack([np.ones_like(t),t,t*t,c,s,t*c,t*s])
Q=np.linalg.qr(nuisance)[0]
signal=g*t**4/24
r=signal-Q@(Q.T@signal)
w=r/(r@signal)
q=h*h*np.cumsum(np.cumsum(w))[:-2]
assert np.max(abs(np.convolve(q,[1,-2,1])/h**2-w))<1e-6
x=np.arange(N+1)/80
z=np.exp(2j*np.pi*x)
H=g*((h+.2*x)**2+h*h/6)/2
A=np.vstack([np.ones_like(x),z.real,z.imag,x*z.real,x*z.imag])
b=np.array([1.,0,0,0,0])
assert max(abs(A@q))<1e-7 and abs(H@q-1)<1e-8
def opt(cost,eq):
    sol=linprog(cost,A_eq=eq,b_eq=b,method='highs-ipm')
    assert sol.success
    return sol
span=-opt(-H,A).fun-opt(H,A).fun
pos=np.maximum(q,0)
ans=opt(np.r_[np.zeros_like(x),-1],np.column_stack([A,A@pos]))
D=ans.x[-1]
for p in (pos,pos-q):
    weights=ans.x[:-1]+D*p
    assert min(weights)>-1e-9 and max(abs(A@weights-b))<1e-7
print('span, efficient span, share, sigma at 1 nm')
print(*(format(v,'.9g') for v in (span,D,D/span,np.linalg.norm(w)*1e-9)))
