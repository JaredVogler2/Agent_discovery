"""Apply moment, breadth and low-frequency diagnostics with exact probability inputs."""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter,defaultdict
import gzip,csv
from mpmath import mp
from generate import cases
mp.dps=60

def read():
    data=defaultdict(dict)
    with gzip.open('profiles.csv.gz','rt') as raw:
        for r in csv.DictReader(raw):
            mass=tuple(map(int,r['numerators'].split()))
            assert sum(mass)==int(r['denominator']) and min(mass)>=0
            profile=tuple((int(r['first'])+j,F(p,sum(mass))) for j,p in enumerate(mass) if p)
            assert sum(i*p for i,p in profile)==0
            data[r['id']][int(r['q'])]=profile
    return data

def V(profile):
    return sum(i*i*p for i,p in profile)/9

def real(v):return mp.mpf(v.numerator)/v.denominator

def contrast(a,b,c):return (12*b-7*a-5*c)/108

@lru_cache(None)
def phase(i,t):return mp.expj(mp.mpf(i)/(3*t))

@lru_cache(None)
def harmonic(profile,t):
    phi=sum(real(p)*phase(i,t) for i,p in profile)
    W=mp.mpf(profile[-1][0]-profile[0][0])/3
    D=(1-abs(phi)**2)*t*t
    den=1-W**2/(12*t*t)
    hi=D/den if den>0 else mp.inf
    assert D-mp.mpf('1e-50')<=real(V(profile))<=hi+mp.mpf('1e-50')
    return D,hi,-mp.log(abs(phi)**2)*t*t

def sign(x):return int(x>0)-int(x<0)

def interval_sign(a,b,r):
    return int(a>r+mp.mpf('1e-9'))-int(b< -r-mp.mpf('1e-9'))

def text(x):return mp.nstr(x,18)

def diagnostics(data):
    rows=[]
    for i,params,s,k,a,b in cases():
        m=data[i]
        assert m[1]==m[5]
        truth=V(b.items())-V(a.items())
        var=[V(m[q]) for q in (2,3,4)]
        point=contrast(*var)
        assert point==truth+(V(k.items())-2)/9
        breadth=[1/(3*max(p for j,p in m[q])) for q in (2,3,4)]
        proxy=real(contrast(*(v*v for v in breadth)))/(2*mp.pi)
        d=dict(id=i,S=params[0] if params else '',K3=params[1] if params else '',
               A=params[2] if params else '',B=params[3] if params else '',asymmetric=int('H' in params),
               truth=truth,v2=var[0],v3=var[1],v4=var[2],estimate=point,
               exact_call=sign(point)*int(abs(point)>F(1,9)),
               exact_wide=sign(point)*int(abs(point)>F(2,9)),
               w2=breadth[0],w3=breadth[1],w4=breadth[2],breadth_proxy=text(proxy),
               breadth_sign=sign(proxy))
        for t in (64,32,16):
            l,h,v=zip(*(harmonic(m[q],t) for q in (2,3,4)))
            lo=contrast(h[0],l[1],h[2])
            hi=contrast(l[0],h[1],l[2])
            assert lo<=real(point)<=hi
            ref=harmonic(m[1],t)[2]
            est=contrast(*(x-ref for x in v))
            call=interval_sign(lo,hi,mp.mpf(1)/9)
            wide=interval_sign(lo,hi,mp.mpf(2)/9)
            assert not call or (call==sign(truth)==d['exact_call'])
            assert not wide or (wide==sign(truth)==d['exact_wide'])
            d.update({k+str(t):v for k,v in dict(log=text(est),lower=text(lo),upper=text(hi),
                        call=call,wide=wide).items()})
        rows.append(d)
    return rows

if __name__=='__main__':
    data=read()
    rows=diagnostics(data)
    assert len(data)==len(rows)==445
    with open('scores.csv','w') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for label in ['two','sharp']:
        overlap=[q for q in range(1,6) if data[label+'0'][q]==data[label+'1'][q]]
        print(label,'identical profiles',overlap)
    for r in rows[-4:]:
        print(r['id'],*(r[key] for key in ['truth','estimate','exact_call','call64','call32','call16']))
    panel=rows[:-4]
    assert all(not r['exact_call'] or r['exact_call']==sign(r['truth']) for r in panel)
    for name,group in [('full',panel),('symmetric',[r for r in panel if not r['asymmetric']]),
                       ('asymmetric',[r for r in panel if r['asymmetric']])]:
        print(name,len(group),'ties',sum(not r['truth'] for r in group))
        for col in ['exact_call','call64','call32','call16','exact_wide','wide64','wide32','wide16','breadth_sign']:
            print(col,sum(bool(r[col]) for r in group),'wrong',sum(r[col]!=0 and r[col]!=sign(r['truth']) for r in group))
        widths=defaultdict(list)
        for r in group:widths[r['w2'],r['w3'],r['w4']].append(r)
        hits=[g for g in widths.values() if {1,-1}<={r['exact_call'] for r in g}]
        print('breadth collision groups',len(hits))
        if hits: print('first examples',[(r['id'],r['exact_call']) for r in hits[0] if r['exact_call']][:10])
