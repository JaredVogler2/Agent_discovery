"""Vertical finite rectangle, horizontal strike-slip specialization of Okada (1985)."""
from fit import *

def corner(y,q,z):
    R=np.sqrt(y*y+q*q+z*z)
    w=R+z
    along=np.arctan(y*z/(q*R))+(y*q/w)*(1/R-.25/w)
    left=q*q/(R*w)-.25*(np.log(w)+z/w+(q/w)**2)
    return np.column_stack([along,left])

def rectangle(y,q,length):
    lo,hi=y-length/2,y+length/2
    return (corner(lo,q,12)-corner(lo,q,2)-corner(hi,q,12)+corner(hi,q,2))/(2*np.pi)

def field(en,length):
    theta=np.radians(320)
    basis=np.array([[np.sin(theta),np.cos(theta)],[-np.cos(theta),np.sin(theta)]])
    y,q=(en@basis.T).T
    # unpack columns
    return rectangle(y,q,length)@basis

def trial(net,length,frame):
    codes,en,_=net
    _,A=system(net,frame)
    y=field(en,length)/np.array([2,3])
    results=[]
    for pair in combinations(range(8),2):
        keep=[i for i in range(8) if i not in pair]
        l,h,_,_=solve(y[keep],A[keep])
        results.append((l,h,' '.join(codes[list(pair)])))
    low,_,i=min(results)
    _,up,j=min(results,key=lambda a:a[1])
    return 2/up,2/low,i,j

if __name__=='__main__':
    nets=read()
    _,en,_=nets['all']
    signal,_=system(nets['all'],'rigid')
    error=np.max(abs(field(en,1e7)-signal*[2,3]))
    print('long rectangle max error',float(error))
    assert error<1e-6
    with open('finite.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('length design frame slip_low slip_high omit_LB omit_UB'.split())
        for length in (20,40,80):
            q=en[:,0]
            y=en[:,1]
            assert np.allclose(rectangle(y,-q,length),rectangle(y,q,length)*[-1,1],atol=1e-13,rtol=0)
            for design in ('peak','spread','near'):
                for frame in ('rigid','affine'):
                    w.writerow([length,design,frame,*trial(nets[design],length,frame)])
