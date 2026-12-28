"""Chebyshev distance LP, with explicit signed-weight lower bound."""
from design import F,sets,powers,save
import numpy as np
from scipy.optimize import linprog
from mpmath import iv
iv.dps=40
controls={'primary':(20,5,0),'rho':(0,5,0),'inertia':(20,0,0),
          'both':(0,0,0),'wide':(20,10,0),'discrepancy':(20,5,F(1,25))}

def fit(xs,n,box):
    c,e,d=box
    x=np.array(xs,float)
    X=np.column_stack((np.ones(len(x)),x**(n/1000),-x,x*x))
    mat=np.vstack([X,-X])
    bounds=[(-c,c),(80,120),(80,120),(-e,e)]
    result=linprog([0]*4+[1],A_ub=np.column_stack((mat,-np.ones(len(mat)))),
                   b_ub=np.tile(float(d)*x*x,2),bounds=bounds+[(None,None)],method='highs-ds',
                   options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    assert result.success,result.message
    v=[min(F(b),max(F(a),F(str(float(z))))) for (a,b),z in zip(bounds,result.x[:4])]
    m=result.ineqlin.marginals
    w={i:F(str(float(z))) for i,z in enumerate(m[len(x):]-m[:len(x)]) if z!=0}
    radius=sum(map(abs,w.values()))
    if not radius:assert d>0 and result.fun<=0
    w={k:z/radius for k,z in w.items()}
    return v,w,bounds

def interval(r):
    return iv.mpf(r.numerator)/r.denominator

def certify(xs,n,v,w,bounds,d):
    p=interval(F(n,1000))
    a,b,c,e=map(interval,v)
    penalty=interval(d)
    sums=[iv.mpf(0) for _ in range(4)]
    loss=iv.mpf(0)
    high=-1e4
    for i,q in enumerate(xs):
        x=interval(q)
        y=x**p
        val=abs(a+b*y-c*x+e*x*x)-penalty*x*x
        high=max(high,float(val.b)+1e-12)
        if i in w:
            z=interval(w[i])
            loss+=abs(z)*penalty*x*x
            for j,t in enumerate((1,y,-x,x*x)):sums[j]+=z*t
    low=sum(min(float((s*t).a) for t in pair) for s,pair in zip(sums,bounds))-float(loss.b)-1e-12
    low,high=max(0,low),max(0,high)
    assert high>=low and high-low<1e-7,(n,v,w,low,high)
    return low,high

def continuous(n,v,high):
    # Linear interpolation remainder. |D''| <= 120*1.05*.05*10+2*5 < 74.
    p=interval(F(n,1000))
    a,b,c,e=map(interval,v)
    denom=256
    while high+74/(8*denom**2)>=.006 and denom<8192:
        denom*=2
        for k in range(denom//8+1,denom,2):
            x=interval(F(k,denom))
            high=max(high,float(abs(a+b*x**p-c*x+e*x*x).b)+1e-12)
        if high>=.006:break
    return high+74/(8*denom**2)

def scan():
    rows=[]
    weights=[]
    for key,box in controls.items():
        for design,xs in sets.items():
            if key!='primary' and design!='fixed':continue
            for n in powers:
                v,w,bounds=fit(xs,n,box)
                lo,hi=certify(xs,n,v,w,bounds,box[2])
                status=[]
                for tol in (.006,.02,.10):
                    status.append('yes' if lo>tol else ('no' if hi<=tol else 'unresolved'))
                upper=continuous(n,v,hi) if design=='grid' and status[0]=='no' else ''
                rows.append([key,design,n,lo,hi,*status,upper,*v])
                weights.extend([[key,design,n,i,xs[i],z] for i,z in sorted(w.items())])
    save('bounds','model design n1000 lower upper detect003 detect010 detect050 continuous_upper rho_diff alt_scale null_scale inertia_diff',rows)
    save('weights','model design n1000 index x signed_weight',weights)
    for key,design in dict.fromkeys((r[0],r[1]) for r in rows):
        for sign in (-1,1):
            part=[r for r in rows if r[:2]==[key,design] and (r[2]-1000)*sign>0]
            first=[]
            for idx in range(5,8):
                tests=[r[idx] for r in part]
                assert 'unresolved' not in tests
                assert tests==sorted(tests)
                first.append(next((r[2] for r in part if r[idx]=='yes'),'-'))
            print(key,design,sign,*first,'gap at 1%',part[9][3:5])
    print('widest LP bracket',max(r[4]-r[3] for r in rows))
    print('maximum continuous upper before first grid separation',max(r[8] for r in rows if r[8]!=''))
    print('maximum support',max(sum(1 for w in weights if w[:3]==r[:3]) for r in rows))

if __name__=='__main__':scan()
