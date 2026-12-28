"""Partial identification from pitch matches. The estimator never reads the hidden pulse weights."""
import csv
import itertools
import numpy as np
from scipy.linalg import eigh

r = np.linspace(0,1,1001)
d2 = 3600


def nodes(m):
    H = np.array([[1,m[0]], [m[0],m[1]]])
    S = np.array([[m[0],m[1]], [m[1],m[2]]])
    if abs(m[1]-m[0]**2)<1e-13:
        assert abs(m[2]-m[0]**3)<1e-13
        return np.array([m[0],m[0]])
    z = eigh(S,H,eigvals_only=True)
    assert 0 < z[0] < z[1] < 1
    return z


def width(z):
    return d2/(-np.log(z))


def constraints(row,bits):
    # The ordered pair limits minimum and maximum respectively. It can be reversed for brackets.
    if bits:
        low = np.array([int(row[f'left{bits}_{j}']) for j in (1,2,3)])/2**bits
        high = low+2.**(-bits)
    else:
        low = high = np.array([float(row[f'm{j}']) for j in (1,2,3)])
    roots = np.arange(1,4,dtype=float)
    one = np.array([high[0],low[0]])
    separate = np.array([np.min(high**(1/roots)),np.max(low**(1/roots))])
    if bits:
        Dl = low[1]-2*r*high[0]+r*r
        Dh = high[1]-2*r*low[0]+r*r
        Nl = low[2]-2*r*high[1]+r*r*low[0]
        Nh = high[2]-2*r*low[1]+r*r*high[0]
        ok = Dl > 1.e-12
        joint = [min(separate[0],np.min(Nh[ok]/Dl[ok])),
                 max(separate[1],np.max(Nl[ok]/Dh[ok]))]
    else:
        joint = nodes(low)
    return width(np.array([one,separate,joint]))


def project(T,W):
    lo,hi = 0.,np.inf
    # Each lower intercept (including zero) must be <= every upper intercept.
    for t,u in zip(T-80,W[:,0]):
        hi = min(hi, u/(4*t))
        for t2,l in zip(T+80,W[:,1]):
            assert t2 != t
            bound = (l-u)/(4*(t2-t))
            if t2 > t:
                lo = max(lo,bound)
            else:
                hi = min(hi,bound)
    if abs(lo-hi) < 1e-10:
        hi = lo = max(0.,(hi+lo)/2)
    return lo,hi


def witness(row,a,B):
    m = np.array([float(row[f'm{j}']) for j in (1,2,3)])
    z = nodes(m)
    p = (z[1]-m[0])/(z[1]-z[0]) if z[0]!=z[1] else .5
    assert 0 <= p <= 1
    T = float(row['T'])
    t = (width(z)-B)/(4*a) if a>1e-11 else np.array([T,T])
    assert np.max(abs(t-T)) <= 80+1e-7
    recon = np.exp(-d2*np.arange(1,4)[:,None]/(B+4*a*t)) @ np.array([p,1-p])
    assert np.max(abs(recon-m)) < 1e-8
    return [*t,p,np.max(abs(recon-m))]


def main():
    totals = {}
    with open('inputs.csv') as file, open('intervals.csv','w') as dst, open('witnesses.csv','w') as proof:
        out = csv.writer(dst,lineterminator='\n')
        out.writerow('mode case bits method lower upper status'.split())
        verify = csv.writer(proof,lineterminator='\n')
        verify.writerow('mode case end alpha B T age1 age2 weight1 max_error'.split())
        for (mode,case), group in itertools.groupby(csv.DictReader(file),key=lambda x:(x['mode'],x['case'])):
            rows = list(group)
            T = np.array([int(v['T']) for v in rows])
            assert list(T)==[200,400,600]
            truth = float(rows[0]['alpha'])
            for bits in ([0,12,16,20] if mode=='normal' else [0]):
                bounds = np.stack([constraints(v,bits) for v in rows], axis=1)
                sizes = []
                for name,W in zip(['one','separate','joint'],bounds):
                    L,U = project(T,W)
                    status = ('empty' if L>U else 'inside' if L-1e-7<=truth<=U+1e-7 else 'excluded')
                    out.writerow([mode,case,bits,name,L,U,status])
                    if mode!='shifted':
                        assert status=='inside'
                    if name=='joint' and bits==0 and L<=U:
                        for end,a in [('min',L),('max',U)]:
                            B = max(0.,np.max(W[:,1]-4*a*(T+80)))
                            for v in rows:
                                verify.writerow([mode,case,end,a,B,v['T'],*witness(v,a,B)])
                    sizes.append((L,U))
                totals.setdefault((mode,bits),[]).append(sizes)
    for (mode,bits),cases in totals.items():
        arr = np.array(cases)
        if mode=='normal':
            s = arr[:,:,1]-arr[:,:,0]
            reduction = 1-s[:,2]/s[:,1]
            assert np.all(s[:,1:]<=s[:,:-1]+1e-8)
            print(bits,len(s),'median widths',*(f'{x:.6f}' for x in np.median(s,axis=0)),
                  'joint reduction min median max',*(f'{x:.6f}' for x in np.quantile(reduction,[0,.5,1])),
                  'nonpositive lower',np.sum(arr[:,:,0]<=0,axis=0))
        if mode=='static':
            print('static',arr)
    with open('intervals.csv') as f:
        from collections import Counter
        print('drift',Counter((x['method'],x['status']) for x in csv.DictReader(f) if x['mode']=='shifted'))


if __name__ == '__main__':
    main()
