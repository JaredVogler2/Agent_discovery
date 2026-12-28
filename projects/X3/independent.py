"""Direct integrated event roots and three-point LP checks, separate from margin formulas."""
from math import exp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,linprog

def boundary(D):
    def progress(i,z):return D*quad(lambda t:exp(i*t),0,z)[0]
    u=brentq(lambda z:progress(2,z)-progress(1,z)-.5,0,1)
    return 3-progress(2,u)
grid=np.linspace(1,4,61)
H=list(map(boundary,grid))
for mode in ['affine','lip']:
    for variation in (0,.5,.75,1,2):
        scores=[]
        for x,h in zip(grid[1:-1],H[1:-1]):
            # Variables h_left, h_inside, h_right, margin
            A=[[1,0,0,1],[0,-1,0,1],[0,0,1,1],[1,0,-1,0],[-1,0,1,0]]
            b=[H[0],-h,H[-1],variation,variation]
            if mode=='affine':
                eq=dict(A_eq=[[4-x,-3,x-1,0]],b_eq=[0])
            else:
                eq={}
                A.extend([[1,-1,0,0],[0,1,-1,0],[-1,1,0,0],[0,-1,1,0]])
                b.extend([.5*(x-1),.5*(4-x),0,0])
            res=linprog([0,0,0,-1],A_ub=A,b_ub=b,bounds=[(0,None)]*3+[(None,None)],**eq)
            assert res.success
            scores.append(-res.fun)
        print(mode,variation,'sampled margin',round(max(0,max(scores)),9))
