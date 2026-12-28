"""Post-result verification of the same mixed endpoints, with integer error allowances."""
from fractions import Fraction
from functools import lru_cache
from math import factorial
import csv
import numpy as np

D=10**28
K=10**14
U=10**13  # angular denominator in degrees
N=32


def arctan(q):
    terms=[Fraction((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(31)]
    return sum(terms[:-1]),sum(terms)


a,b=arctan(5)
c,d=arctan(239)
# Machin identity and alternating-series bounds.
PI=int(D*(16*a-4*d))
assert PI+1>D*(16*b-4*c)
assert Fraction(8,5)**35/factorial(35)<Fraction(1,D)
assert Fraction(2,61*3**61)*Fraction(9,8)<Fraction(1,D)


def ln_unit(m):
    # log(m/D) for D<=m<=2D, via 30 odd powers of (m-D)/(m+D).
    assert D<=m<=2*D
    y=(m-D)*D//(m+D)
    power=y
    yy=y*y
    acc=0
    for odd in range(1,61,2):
        acc+=power//odd
        power=power*yy//(D*D)
    return 2*acc


TWO=ln_unit(2*D)


@lru_cache(maxsize=50000)
def term(q):
    # Log-sine of q/(2*N*U) degrees. Return approximate log scaled
    # by K and a rigorous lower bound on sine scaled by D.
    assert 0<q<=90*2*N*U
    z=q*PI//(180*2*N*U)
    p=z
    acc=z
    for j in range(1,17):
        p=p*z*z//(D*D*2*j*(2*j+1))
        acc+=(-1)**j*p
    assert acc-50>D//1000 and acc<2*D
    shifts=0
    m=acc
    while m<D:
        m*=2
        shifts+=1
    assert shifts<=10
    return ((ln_unit(m)-shifts*TWO)*K//D,acc-50)


def evaluate(case,d,t,which):
    # t is an integer number of units 1/U degree. Build the scores
    # on each directed edge. Dynamic paths join opposite corners.
    tables=[]
    cap=0
    i,j=np.indices((N+1,N+1))
    for l,mode in enumerate(case['mode'],1):
        a,b=(int(case[f'{p}{l}']) for p in ['alpha','beta'])
        assert 2*t<min(b,a-b,180-a-b)*U
        slope=d if mode=='S' else -d
        if which=='local':
            x=y=0
            shift=N*slope
        else:
            x,y=i,j
            shift=N-np.maximum(i,j) if slope>0 else -np.minimum(i,j)
        W=0
        for sign in (1,-1):
            base=N*U*(a+sign*b)
            if mode=='C':
                base=180*N*U-base
            step=2*t if mode=='S' else -2*t
            index=y-x+sign*shift
            if which=='local':
                W+=d*sign*term(base+step*index)[0]
            else:
                terms=[term(base+k*step) for k in range(-N,N+1)]
                assert index.min()>=-N and index.max()<=N
                assert max(abs(z[0]) for z in terms)<10**16
                W+=d*sign*np.array([z[0] for z in terms],dtype=np.int64)[N+index]
                if d==sign and which=='upper':
                    sin_lower=min(z[1] for z in terms)
                    cap+=K*(t*(PI+1))**2//(2*(U*180*N*sin_lower)**2)+1
        tables.append(W)
    if which=='local':
        return sum(tables)
    p,q,r,s=tables
    pq=np.max(p[:,:,None]+q[None,:,:],axis=1)
    rs=np.max(r[:,:,None]+s[None,:,:],axis=1)
    return int((pq+rs.T).max())+cap


def main():
    with open('cases.csv') as f:
        records={r['id']:r for r in csv.DictReader(f) if r['family']=='mixed'}
    with open('certificates.csv') as f:
        cert={r['id']:r for r in csv.DictReader(f)}
    margins=[]
    with open('proposals.csv') as f:
        for row in csv.DictReader(f):
            k=row['id']
            if k not in records:
                continue
            src=records.pop(k)
            out=cert.pop(k)
            d=int(row['direction'])
            L,H=[Fraction(row[z])*U for z in ('lo32','hi32')]
            assert 0<L<H and L.denominator==H.denominator==1
            L,H=int(L),int(H)
            t=int(Fraction(row['ind'])*U)
            l,h=t-1000,t+1001
            assert l>0
            checks=[-evaluate(src,d,0,'local'),-evaluate(src,d,l,'local'),evaluate(src,d,h,'local'),
                    -evaluate(src,d,L,'upper'),evaluate(src,d,H,'lower')]
            # At most 2 fixed-point units per log, eight logs in each score.
            assert min(checks)>16,(k,checks)
            margins.append(min(checks)-16)
            assert int(out['ratio_lower'])*h<=L*10**9
            assert int(out['ratio_upper'])*l>=H*10**9
            assert int(out['width_upper'])*l>=(H-L)*10**9
    assert len(margins)==427 and not cert
    print('verified',len(margins),'smallest padded margin in 1e-14 units',min(margins))


if __name__=='__main__':
    main()
