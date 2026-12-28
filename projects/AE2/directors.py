"""Periodically relaxed directors. All columns are dimensionless."""
import numpy as np
import csv
from contact import widths,thick
from cycles import load,families

def solve(cross,words,r,e,k):
    b=np.array(widths(cross,r))
    g=1-.5*(b+np.roll(b,-1))
    signs=np.array([list(map(int,w)) for w in words])
    d=thick*(np.roll(signs,-1,axis=1)-signs)
    l0=np.hypot(g,d)
    l=np.hypot(g+e,d)
    a=np.arctan2(d,g+e)
    da=-d/l**2
    ext=(((l-l0)**2)/(2*l0)).sum(axis=1)
    dext=((l-l0)*(g+e)/(l0*l)).sum(axis=1)
    m=len(g)
    eye=np.eye(m)
    diff=np.roll(eye,-1,axis=0)-eye
    H=2*eye+k*diff.T@diff
    rhs=a+np.roll(a,1,axis=1)
    theta=np.linalg.solve(H,rhs.T).T
    residual=np.max(abs(theta@H-rhs))
    lam=2+k*(2-2*np.cos(2*np.pi*np.arange(m)/m))
    independent=np.fft.ifft(np.fft.fft(rhs,axis=1)/lam,axis=1)
    discrepancy=np.max(abs(theta-independent))
    nxt=np.roll(theta,-1,axis=1)
    rot=.5*((theta-a)**2+(nxt-a)**2+k*(nxt-theta)**2).sum(axis=1)
    if not k:
        assert np.max(abs(rot-.25*((a-np.roll(a,1,axis=1))**2).sum(axis=1)))<1e-12
    drot=((2*a-theta-nxt)*da).sum(axis=1)
    return np.column_stack((ext,rot,ext+rot,dext,drot,dext+drot)),residual,discrepancy

if __name__=='__main__':
    err=np.zeros(5)
    controls={}
    first={}
    with open('mechanics.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['p','q','cell','family','e','k','length','rotation','energy','d_length','d_rotation','force','squared_force','minus1pct','plus1pct'])
        for p,q,tag,r,c,rows in load():
            for direction,own,cross,words in families(r,c,rows):
                w=np.array(widths(own,p/q))
                wide=np.array(list(map(int,own))) if direction=='row' else np.zeros_like(w)
                for e in (0.,.01,.05,.1):
                    for k in (0.,.1,1.,10.):
                        values,residual,discrepancy=solve(cross,words,p/q,e,k)
                        result=np.r_[w@values,(w**2)@values[:,-1],
                                    (w*(1-.01*wide))@values[:,-1],(w*(1+.01*wide))@values[:,-1]]
                        key=p,q,direction,e,k
                        if tag=='A':
                            first[key]=result
                        else:
                            diff=result-first.pop(key)
                            err[0]=max(err[0],max(abs(diff[:6])))
                            if (p,q)==(2,1):
                                err[3:]=np.maximum(err[3:],[abs(diff[6]),abs(diff[8])])
                        err[1:3]=np.maximum(err[1:3],[residual,discrepancy])
                        if (p,q)==(2,1):
                            controls[tag,direction,e,k]=result[1]
                        wr.writerow([p,q,tag,direction,e,k,*[format(x,'.13g') for x in result]])
    assert not first
    print('max contrast over weighted base outputs, stationarity, Fourier discrepancy')
    print(' '.join(format(v,'.4g') for v in err[:3]))
    print('max force gap squared weight and +1% detuning at r=2')
    print(' '.join(format(v,'.9g') for v in err[3:]))
    print('A rotation increase k=0 to k=10 at r=2 e=.05')
    for family in ['row','column']:
        delta=controls['A',family,.05,10]-controls['A',family,.05,0]
        print(family,format(delta,'.9g'))
        assert delta>1e-8
    assert err[:3].max()<1e-9 and min(err[3:])>1e-8
