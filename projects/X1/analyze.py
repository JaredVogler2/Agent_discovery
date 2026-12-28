"""Analytical bounds plus max/min-plus search over shared corrections."""
import csv,itertools
from collections import Counter
import numpy as np
from scipy.optimize import brentq
from kinematics import verify


def logm(a,b,s):
    X=np.radians((a+b)/2)
    Y=np.radians((a-b)/2)
    return np.where(s==1,np.log(np.cos(X)/np.cos(Y)),np.log(np.sin(X)/np.sin(Y)))


# Integer grid indices enforce four-direction flatness before any floating arithmetic.
moves=np.array([(x,y,u) for x,y,u in itertools.product(range(-4,5),repeat=3)
                if abs(x+u-y)<=4]).T
I,J,U=moves


def lattice(a,b,s,t):
    vals=logm(a[:,None]+(J-I)*t/4,b[:,None]+(U-J)*t/4,s[:,None])
    ans=[]
    for ext,sign in [(np.minimum,-1),(np.maximum,1)]:
        independent=ext.reduce(vals,axis=1).sum()
        expected=logm(a,b-sign*2*t*s,s).sum()
        assert abs(independent-expected)<1e-10
        W=np.full((4,9,9),-sign*np.inf)
        for i in range(4):
            ext.at(W[i],(I+4,J+4),vals[i])
        H=W[0]
        for R in W[1:]:
            H=ext.reduce(H[:,:,None]+R[None,:,:],axis=1)
        coupled=ext.reduce(H.diagonal())
        assert sign*(independent-coupled)>=-1e-10
        ans.extend([independent,coupled])
    return ans


def main():
    status=Counter()
    extrema=[]
    margins=[]
    mixed=[]
    with open('cases.csv') as src,open('results.csv','w',newline='') as dst,open('grid.csv','w',newline='') as ff:
        out=csv.writer(dst)
        out.writerow('id status nominal margin ind fixed explicit max_closure min_side max_error'.split())
        grid=csv.writer(ff)
        grid.writerow('id test t ind_min shared_min ind_max shared_max'.split())
        for row in csv.DictReader(src):
            k,kind,mode=row['id'],row['family'],row['mode']
            e=float(row['epsilon'] or 0.)
            a,b=[np.array([float(row[f'{q}{i}']) for i in range(1,5)]) for q in ('alpha','beta')]
            s=np.array([1 if c=='C' else -1 for c in mode])
            assert sum(a)==360 and s.sum()==0
            margin=min(*b,*(a-b),*(180-a-b))
            base=logm(a,b,s).sum()
            direction=np.sign(base)*s
            def residual(t):
                return logm(a,b+2*t*direction,s).sum()
            z=np.zeros(4)
            ok=abs(base)<1e-12
            checks=[verify(a,b,mode,z,z,z,ok)]
            if ok:
                status[kind,'compatible']+=1
                out.writerow([k,'compatible',base,margin,0.,0.,0.,*checks[0]])
                continue
            assert kind!='control'
            if residual(margin/4)*np.sign(base)>=-1e-12:
                assert kind=='mixed'
                status[kind,'margin']+=1
                out.writerow([k,'margin',base,margin,'','','',*checks[0]])
                continue
            ind=brentq(residual,0,margin/4,xtol=1e-14)
            fixed=ind*2
            assert 4*ind<margin and abs(residual(ind))<1e-10
            checks.append(verify(a,b,mode,z,fixed*direction,fixed*direction))
            status[kind,'tested']+=1
            witness=''
            if kind=='sharp':
                assert abs(ind-e/2)<1e-10 and base<0
                witness=e
                checks.append(verify(a,b,mode,z,-s*e,-s*e))
                ts=[('ind',ind),('three_quarters',.75*e),('near',.99*e),('sharp',e)]
            elif kind=='lower':
                witness=e/2
                y=witness*np.array([1,-1,-1,1])
                x=np.roll(y,1)
                u=-s*witness
                v=x+u-y
                assert max(abs(v))<=witness
                checks.append(verify(a,b,mode,y,u,v))
                ts=[('lower',witness)]
                print('lower',e,ind,witness,witness/ind)
                if e==.0625:
                    assert witness/ind<1.02
            else:
                ts=[('ind',ind),('fixed',fixed)]
            for test,t in ts:
                result=lattice(a,b,s,t)
                low,high=result[1::2]
                grid.writerow([k,test,t,*result])
                if kind=='sharp':
                    if test=='sharp':
                        assert abs(high)<1e-10
                    else:
                        margins.append(-high)
                        assert high< -1e-10
                elif test=='ind':
                    slack=low if base>0 else -high
                    assert slack>1e-10
                    mixed.append(slack)
                else:
                    assert low<=1e-10 and high>=-1e-10
            c,l,r=zip(*checks)
            extrema.extend(checks)
            out.writerow([k,'tested',base,margin,ind,fixed,witness,max(c),min(l),max(r)])
    print('counts',sorted(status.items()))
    print('minimum sharp negative log margin',min(margins))
    print('minimum mixed independent-budget exclusion',min(mixed))
    c,l,r=zip(*extrema)
    print('max closure, min side, max kinematic error',max(c),min(l),max(r))


if __name__=='__main__':
    main()
