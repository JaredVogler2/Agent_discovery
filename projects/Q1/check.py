"""Test a frozen synthetic case using rational intervals."""
from model import *
from follow import envelope
from itertools import combinations,product
import csv

def encode(v):
    return ' '.join(f'{a}:{b}' for a,b in v)

@cache
def local(x):
    return [(p,q) for p,q in pairwise(data()) if min(t[1]-3*t[2] for t in (p,q))<=x+40
            and max(t[1]+3*t[2] for t in (p,q))>=x-40]

def calc(x,m,w,lab,u=0,v=0,ref=None,rho=0):
    pieces=[]
    for p,q in local(x):
        val=piece(segment(p,w,lab,u,v),segment(q,w,lab,u,v),x) if ref is None else envelope(p,q,x,w,lab,ref,rho)
        if val:pieces.append(val)
    c=merge(a for a,b in pieces)
    h=correct(merge(b for a,b in pieces),m)
    return c,h

def async_set(c,m):
    out=[]
    for l,h in c:
        b=[]
        for p,q in pairwise(data()):
            t,T=p[0],q[0]
            if T<l-5 or t>h+5:continue
            for z in (max(t,l-5),min(T,h+5)):
                f=Q(z-t,T-t)
                v=mix(p[3],q[3],f)
                d=mix(p[4],q[4],f)+20
                b.append((v-d,v+d))
        out.append((m-max(r for a,r in b),m-min(a for a,r in b)))
    return merge(out)

def common(sets):
    x,y,z=sets
    return intersect(intersect(x,y),z)

def hull(s):
    return ((s[0][0],s[-1][-1]),) if s else ()

def witness(x,m,d,w=0,lab=20,u=0,v=0,prev=lo):
    for p,q in local(x):
        P,T=segment(p,w,lab,u,v),segment(q,w,lab,u,v)
        val=piece(P,T,x)
        if val is None:continue
        (a,b),_=val
        r=clip(P[3],T[3],P[4],T[4],m-d)
        if r is None:continue
        j=max(prev,a,mix(p[0],q[0],r[0]))
        k=min(b,mix(p[0],q[0],r[1]))
        if j<=k:return j
    return None

def ordered_witness(joint,pairs,w,lab,u,v):
    for a,b in joint:
        for d in (min(b,max(a,Q(0))),(a+b)/2,a,b):
            times=[]
            for x,m in pairs:
                t=witness(x,m,d,w,lab,u,v,times[-1] if times else lo)
                if t is None:break
                times.append(t)
            if len(times)==3:
                return ' '.join(map(str,[d,*times]))
    raise AssertionError('unresolved chronology',joint,pairs,w,lab,u,v)

def evaluate(tag,pairs,settings,details,checks,witnesses):
    def test(kind,w,lab=20,u=0,v=0,ref=None,rho=0,detail=False):
        z=[calc(x,m,w,lab,u,v,ref,rho) for x,m in pairs]
        cal,marg=zip(*z)
        if kind=='async':
            marg=[async_set(c,m) for c,(_,m) in zip(cal,pairs)]
        if detail:
            for (x,m),dates,corr in zip(pairs,cal,marg):
                details.writerow([tag,kind,x,m,encode(dates),encode(corr)])
        ordered=all(a and b and a[-1][1]<=b[0][0] for a,b in pairwise(cal))
        joint=common(marg)
        hulljoint=common([hull(r) for r in marg])
        widths=[width(marg[i],marg[j]) for i,j in combinations(range(3),2)]
        proof=''
        if joint and kind not in ('async','mixture'):
            proof=ordered_witness(joint,pairs,w,lab,u,v)
        if joint and kind=='mixture':assert ordered
        checks.writerow([tag,kind,w,lab,u,v,ref,rho,int(ordered),*widths,encode(hulljoint),encode(joint),proof])
        if kind=='nominal':
            assert not joint and hulljoint
            for i,j in combinations(range(3),2):
                l,h=max(intersect(marg[i],marg[j]),key=lambda z:z[1]-z[0])
                d=(l+h)/2
                witnesses.writerow([tag,i,j,d,witness(*pairs[i],d),witness(*pairs[j],d)])
        return bool(joint),ordered
    test('nominal',0,detail=True)
    test('outer',1,detail=True)
    test('async',1,detail=True)
    for u,v in product([Q(i,2) for i in range(-2,3)],repeat=2):
        test('joint_shift',0,u=u,v=v)
    for w,lab in product([Q(i,2) for i in range(5)],[10,20,30,40]):
        test('outer_grid',w,lab)
    # Nested bands allow binary search of the first compatible grid value.
    a,b=0,301
    while b-a>1:
        m=(a+b)//2
        if test('boundary',Q(m,100))[0]:b=m
        else:a=m
    print(tag,'outer transition',a,b)
    if settings is not None:
        w,ref=settings
        for k in range(21):
            test('mixture',w,ref=ref,rho=Q(k,20),detail=(k==0))

if __name__=='__main__':
    with open('triples.csv') as f,open('details.csv','w') as d,open('checks.csv','w') as c,open('witnesses.csv','w') as w:
        from itertools import groupby
        details,checks,witnesses=(csv.writer(out,lineterminator='\n') for out in (d,c,w))
        details.writerow('case kind x m dates corrections'.split())
        checks.writerow('case kind w lab u v ref rho separated W01 W02 W12 hull intersection witness'.split())
        witnesses.writerow('case i j delta ti tj'.split())
        for (mode,scale,ref),g in groupby(list(csv.reader(f))[1:],lambda r:tuple(r[:3])):
            evaluate(mode+scale,[tuple(map(int,r[3:])) for r in g],(Q(scale),int(ref)) if mode=='shared' else None,details,checks,witnesses)
