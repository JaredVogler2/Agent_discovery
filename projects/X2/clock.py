"""Projective inverse for six circular rays without intrinsic or extrinsic calibration."""
from mpmath import mp
from geometry import deg,eps,spin,orbit,day,solar


def cross(a,b):
    return mp.matrix([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])


def recover(spec,a,times,P):
    _,L,M,phi,_=spec
    lines=[cross(P[i],P[i+1]) for i in (0,2,4)]
    if any(abs(mp.fdot(lines[j],P[i]))<mp.mpf('1e-45') for j in range(3)
           for i in range(6) if i//2!=j):
        return None
    D=orbit*day*M
    angles=[phi*deg,mp.mpf(0),-phi*deg]
    A=mp.matrix(2,2)
    rhs=mp.matrix(2,1)
    for row,j in enumerate((1,2)):
        others=[k for k in range(3) if k!=j]
        U,V=[cross(lines[j],lines[k]) for k in others]
        # Homogeneous area in the coordinate pair with largest baseline.
        r=max(range(3),key=lambda k:abs(lines[j][k]))
        def det(u,v):
            return cross(u,v)[r]
        X,Y=P[2*j:2*j+2]
        C=det(U,X)*det(V,Y)/(det(V,X)*det(U,Y))
        u,v=[mp.pi/2+mp.atan(mp.cos(eps)*mp.tan((angles[k]-angles[j])/2)) for k in others]
        g=2*(L*deg+orbit*times[2*j])+D-u-v
        A[row,0]=mp.cos(g)
        A[row,1]=-mp.sin(g)
        rhs[row]=(C*mp.cos(u-v-D)-mp.cos(v-u-D))/(C-1)
    co,si=mp.lu_solve(A,rhs)
    tau=mp.atan2(si,co)/(2*orbit)
    rays=[solar(spec,a,t+tau)[0] for t in times]

    def frame(v):
        F=mp.matrix([[v[j][i] for j in range(3)] for i in range(3)])
        return F*mp.diag(list(mp.lu_solve(F,v[3])))

    H=frame(P)*frame(rays)**-1
    H*=mp.sign(mp.det(H))/mp.norm(H[2,:])
    p=(H[0,:]*H[2,:].T)[0]
    q=(H[1,:]*H[2,:].T)[0]
    h=mp.norm(H[0,:]-p*H[2,:])
    K=mp.matrix([[-h,0,p],[0,-h,q],[0,0,1]])
    R=K**-1*H
    worst=mp.mpf(0)
    for i,s in enumerate(rays):
        v=K*R*s
        assert v[2]>0
        worst=max(worst,*(abs(P[i][k]-v[k]/v[2]) for k in (0,1)))
    return tau,R,mp.matrix([p,q,h]),worst,abs(mp.det(A))
