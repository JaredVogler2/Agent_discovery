"""Interpolate the vacancy fourth-order coefficient from integer evaluations."""
from fractions import Fraction as F
from itertools import product
from math import prod

def radius(i,j):
    return max(abs(i),abs(j),abs(i+j))

sites=[(i,j) for i,j in product(range(-3,4),repeat=2) if 0<radius(i,j)<=3]
star=[x for x in sites if radius(*x)==1]
inside=[x for x in sites if radius(*x)<=2]

def coefficient(a,b,c):
    # Evaluate a formal fixed-neighbor polynomial. The values at large
    # arguments are interpolation data only, not physical energies.
    def E(t):
        pos={}
        for i,j in sites:
            k=i*i+i*j+j*j
            factor=1+t*t*{1:a,3:b,4:c}.get(k,0)
            sg=(1 if (i-j)%3==1 else -1) if k==1 else 0
            pos[i,j]=(factor*i-sg*(i+2*j)*(t//3),
                      factor*j+sg*(2*i+j)*(t//3))
        result=0
        for i,j in inside:
            qx=qy=px=py=0
            for h,k in star:
                y=i+h,j+k
                if y==(0,0):continue
                u=pos[y][0]-pos[i,j][0]
                v=pos[y][1]-pos[i,j][1]
                s=u*u+u*v+v*v
                if y in inside:result+=12*(s-1)**2
                qx+=u
                qy+=v
                px+=u*s
                py+=v*s
            D=(qx*py-qy*px)**2
            # 192 times energy: 192*(-3/4/36)=-4; 192*9/64=27.
            result+=27*D**2-4*D
        return result
    # Even by rotation. Degree <=32 in t. Remove the zero constant
    # and divide by t^2; the linear coefficient in t^2 is sought.
    nodes=[(3*i)**2 for i in range(1,17)]
    out=0
    for i,x in enumerate(nodes,1):
        other=[j for j in nodes if j!=x]
        weight=prod(F(-j,x-j) for j in other)*(-sum(F(1,j) for j in other))
        out+=weight*F(E(3*i),192*x)
    return out

for a,b,c in product(range(3),repeat=3):
    calc=coefficient(a,b,c)
    expected=F(2153,2)-a-15*b+4*c+F(15*a*a+27*b*b+36*c*c,2)-9*a*b-12*a*c
    assert calc==expected,(a,b,c,calc,expected)
print('27 coefficient evaluations matched')

