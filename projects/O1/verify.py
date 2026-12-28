"""Check the stored development and replication certificates without a solver."""
from fractions import Fraction as Q
from itertools import pairwise,combinations
from collections import defaultdict
import gzip,csv,json

S=10**8
def rows(path):
    with open(path+'.csv') as f:return list(csv.DictReader(f))

def intervals(pairs,k,dropped):
    e=Q({'wide20':20,'wide40':40}.get(k,5),100)
    out=[]
    for i,(x,y) in enumerate(pairs):
        a=[x] if k=='tokyo' else [y] if k=='jtwc' else [x,y]
        out.append(None if i==dropped else (min(a)-e,max(a)+e))
    return out

def gates(box,x,u,m,scale):
    assert len(x)==len(box)
    assert all(b is None or b[0]<=Q(z,S)<=b[1] for b,z in zip(box,x))
    if m==0:
        assert len(u)==len(x)-2 and scale==S
        for i,z in enumerate(u):assert x[i]+x[i+2]-2*x[i+1]==z
    else:
        assert len(u)==m*(len(x)-1)
        # Integrate at zero initial speed. Residual position must be affine.
        distance=speed=0
        inc=[]
        for j,z in enumerate(u):
            distance+=2*speed+z
            speed+=z
            if (j+1)%m==0:
                i=(j+1)//m
                inc.append(2*m*m*scale*(x[i]-x[i-1])-S*distance)
                distance=0
        assert len(set(inc))==1
    return Q(max(map(abs,u)),scale)

def lower(box,y,continuous):
    assert len(y)==len(box)-2
    y=[0,*y,0]
    coeff=[0]*len(box)
    den=0
    for i,(a,b) in enumerate(pairwise(y)):
        coeff[i]+=b-a
        coeff[i+1]-=b-a
        if continuous:den+=Q(a*a+b*b,2*abs(a-b)) if a*b<0 else Q(abs(a+b),2)
        else:den+=abs(a)
    if den==0:return 0
    num=0
    for b,c in zip(box,coeff):
        if b is None:assert c==0
        else:num+=min(c*b[0],c*b[1])
    return num/den

def check_triples(box):
    ints=[tuple(int(w*S) for w in b) if b else None for b in box]
    J=T=Q(0)
    for a,b,d in combinations([j for j,t in enumerate(box) if t],3):
        u,v=b-a,d-b
        aa,bb,dd=ints[a],ints[b],ints[d]
        n=max(v*aa[0]+u*dd[0]-(u+v)*bb[1],(u+v)*bb[0]-v*aa[1]-u*dd[1])
        den=u*v*(u+v)*S
        if 2*n*T.denominator>T.numerator*den:T=Q(2*n,den)
        if u==v==1:J=max(J,Q(2*n,den))
    return J,T

def check(tag):
    data=defaultdict(list)
    for p in rows(tag+'_panel'):
        d=data[p['sid']]
        assert int(p['index'])==len(d)
        d.append((Q(p['tokyo']),Q(p['jtwc'])))
    seen=set()
    results=rows(tag+'_results')+rows(tag+'_delete')
    with gzip.open(tag+'_certs.jsonl.gz','rt') as f:certs=[json.loads(line) for line in f]
    for c,r in zip(certs,results,strict=True):
        sid,k,i,m=c['sid'],c['case'],c['omit'],c['m']
        assert (sid,k,i,m)==(r['sid'],r['case'],int(r['omit']),int(r['m']))
        assert (sid,k,i) not in seen
        seen.add((sid,k,i))
        box=intervals(data[sid],k,i)
        J,T=check_triples(box)
        assert (J,T)==(Q(r['J']),Q(r['T']))
        E,F,A,B=[Q(r[s]) for s in ['E_low','E_high','A_low','A_high']]
        for key,q,l,h,prior in [('discrete',0,E,F,T),('continuous',m,A,B,E)]:
            z=c[key]
            assert h==gates(box,z['x'],z['z'],q,z['scale'])
            assert l==max(prior,lower(box,z['y'],bool(q)))
        assert J<=T<=E<=F and E<=A<=B and F-E<=Q(1,100000) and B-A<=B/50+Q(1,100000)
        assert A<=2*T
        for name,l,h,cut in [('threshold',A,B,Q(1,5)),('material',A,B,max(T+Q(1,20),6*T/5)),
                             ('continuous',A-F,B-E,Q(1,20))]:
            flag='yes' if l>cut else ('no' if h<=cut else 'open')
            assert r[name]==flag
    assert {(x,k,-1) for x in data for k in ('main','tokyo','jtwc','wide20','wide40')}=={v for v in seen if v[-1]==-1}
    print(tag,'full and deletion certificates verified',len(seen))

if __name__=='__main__':
    for tag in ['development','reserved']:check(tag)
