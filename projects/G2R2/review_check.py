"""Independent check of G2R2. Roots via true interior and B-space inequalities."""
import csv
from itertools import product,combinations
from fractions import Fraction as F
from math import exp,log,log2

def support(v,r,adj):
    return [(i,j,v[i]<v[j]) for i,j in combinations(range(len(v)),2)
            if (not adj or j==i+1) and abs(v[j]-v[i])>2*r]


def feasible(edges,t,powers):
    L,U=0,None
    for i,j,up in edges:
        b=(t[j]-t[i])/(powers[i]-powers[j])
        if up:
            L=max(L,b)
        elif U is None or b<U:
            U=b
        if U is not None and L>=U:
            return False
    return True


def interval(t,edges,true):
    def ok(tau):
        return feasible(edges,t,[exp(-s/tau) for s in t])
    assert ok(true)
    def side(bound):
        if ok(bound):
            return bound
        left,right=true,bound
        while abs(right-left)>1e-12:
            mid=(left+right)/2
            if ok(mid):
                left=mid
            else:
                right=mid
        return (left+right)/2
    return side(1/64),side(8)


def forecast():
    results={}
    maxerr=0
    for r in csv.DictReader(open('samples.csv')):
        tau,T,N,mode=float(r['tau']),int(r['T']),int(r['N']),r['mode']
        y=list(map(float,r['samples'].split()))
        assert len(y)==N+1
        a=tau/T
        if mode=='flat':
            assert len(set(y))==1
        else:
            for i,value in enumerate(y):
                x=1-i/N+a-2*a*exp(-i/N/a)/(1+exp(-1/a))
                maxerr=max(maxerr,abs(value-x-x**3-(-1)**i*float(r['radius'])))
        for adj in [False,True]:
            e=support(y,float(r['radius']),adj)
            t=[T*i/N for i in range(N+1)]
            results[tau,T,N,mode,adj]=interval(t,e,tau)
    assert len(results)==288 and maxerr<1e-12
    return results


def exact():
    rows={}
    for times in [(0,1,2,3,4),(0,1,3,6,10)]:
        for values in product(range(3),repeat=5):
            for radius in [0,.5]:
                e=support(values,radius,False)
                feasible_q=[j for j in range(1,16) if feasible(e,times,[F(j,16)**s for s in times])]
                if feasible_q:
                    assert feasible_q==list(range(min(feasible_q),max(feasible_q)+1))
                rows[times,values,radius]=feasible_q
    return rows


def crossing(tau,d):
    B=tau*exp(.4/tau)
    return tau*log(B*(exp(d/tau)-exp(-d/tau))/(2*d))


if __name__=='__main__':
    results=forecast()
    exact_rows=exact()
    print('Grid',len(exact_rows),sum(map(len,exact_rows.values())))
    def width(x):
        return log2(x[1]/x[0])
    for mode in ['exact','bounded','flat']:
        single=[]
        paired=[]
        ratios=[]
        for (tau,T,N,m,adj),x in results.items():
            if m!=mode or adj:continue
            single.append(width(results[tau,T,N,m,True])-width(x))
            if T==1:
                y=results[tau,2,N,m,False]
                joined=max(x[0],y[0]),min(x[1],y[1])
                paired.append(min(width(x),width(y))-width(joined))
                if N==64:
                    ratios.append(x[1]/x[0])
        print(mode,'improvements',max(single),max(paired),'64 ratios',ratios)

    for r in csv.DictReader(open('exact.csv')):
        key=tuple(map(int,r['times'].split())),tuple(map(int,r['observations'])),int(r['twice_radius'])/2
        assert exact_rows.pop(key)==[j+1 for j,x in enumerate(r['feasible_q_bits']) if x=='1']
    assert not exact_rows
    tested=set()
    error=0.
    for r in csv.DictReader(open('intervals.csv')):
        for adj,prefix in [(False,''),(True,'adjacent_')]:
            key=float(r['tau']),int(r['T']),int(r['N']),r['mode'],adj
            ref=results[key]
            tested.add(key)
            diff=[abs(float(r[prefix+f])-v) for f,v in zip(('lower','upper','width'),(*ref,width(ref)))]
            error=max(error,*diff[:2])
            assert max(diff)<1e-8
            assert int(r[prefix+'skipped'])==sum(min(abs(j/64-s) for s in ref)<=1e-8 for j in range(1,513))
    assert tested==set(results) and error<1e-9
    print('Maximum endpoint difference',error)
    joined_keys=set()
    for r in csv.DictReader(open('joined.csv')):
        tau,N,mode=float(r['tau']),int(r['N']),r['mode']
        x,y=[results[tau,T,N,mode,False] for T in [1,2]]
        join=max(x[0],y[0]),min(x[1],y[1])
        expected=*join,width(join),min(width(x),width(y))-width(join)
        assert all(abs(float(r[k])-v)<1e-8 for k,v in zip(('lower','upper','width','gain'),expected))
        joined_keys.add((tau,N,mode))
    assert len(joined_keys)==72
    for r in csv.DictReader(open('crossings.csv')):
        tau=float(r['tau'])
        for tag,d in [('outer',.10),('inner',.05)]:
            m=crossing(tau,d)
            assert abs(float(r[tag+'_start'])-(m-d))<1e-10
            assert abs(float(r[tag+'_end'])-(m+d))<1e-10
        assert abs(float(r['recovered_tau'])-tau)<1e-8
        assert float(r['latent_error'])<1e-8
    print('All archived checks passed')
