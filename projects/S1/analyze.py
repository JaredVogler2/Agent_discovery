"""Delay-bin transport over weekly planting masses."""
from datetime import date
from collections import defaultdict
from itertools import combinations
import csv,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def load(state):
    data=defaultdict(dict)
    prev={}
    with open(state+'.csv') as src:
        for row in csv.DictReader(src):
            y=int(row['release'][:4])
            day=date.fromisoformat(row['sunday'])
            assert day.weekday()==6
            week=(day-date(y,1,1)).days//7
            key=row['stage'],week
            if row['current']:
                assert key not in data[y]
                data[y][key]=[int(row['current'])]
            if row['previous']:
                prev[y,key[0],week-1]=int(row['previous'])
    for (y,stage,t),v in prev.items():
        if (stage,t) in data[y]:
            data[y][stage,t].append(v)
    return data


def audit(data,state):
    with open(state+'-audit.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow('year stage weeks linked changed max_revision decreases E_gt_P'.split())
        for y,obs in data.items():
            for stage in 'PE':
                values=[obs[k] for k in sorted(obs) if k[0]==stage]
                rev=[abs(a[0]-a[1]) for a in values if len(a)==2]
                decreases=sum(a[0]>b[0] for a,b in zip(values,values[1:]))
                early=sum(v[0]>obs['P',t][0] for (s,t),v in obs.items() if s=='E' and ('P',t) in obs)
                out.writerow([y,stage,len(values),len(rev),sum(d>0 for d in rev),
                              max(rev,default=''),decreases,early if stage=='E' else ''])


def bands(values,e,scenario):
    v=values if scenario in ('revised','drift') else values[:1]
    r=.05 if scenario=='drift' else 0
    return max(0,min(v)*(1-r)-e),min(100,max(v)*(1+r)+e)


def solve(data,years,e,model,scenario='base'):
    qs=np.arange(8) if scenario=='wide' else (np.arange(1,4) if scenario=='narrow' else np.arange(6))
    weeks=[t for y in years for s,t in data[y]]
    ii=np.arange(min(weeks)-max(7,qs[-1]+2),max(weeks)+2)
    Q,T,H=np.meshgrid(qs,ii,[0,1],indexing='ij')
    dim=len(qs)+len(years)*Q.size
    m=np.eye(len(qs),dim)
    A,B,C,D=[],[],[],[]
    def le(a,b):
        A.append(a)
        B.append(b)
    def eq(a,b):
        C.append(a)
        D.append(b)
    eq(m.sum(axis=0),100)
    for h,y in enumerate(years):
        def row(mask):
            a=np.zeros(dim)
            a[len(qs):].reshape(len(years),*Q.shape)[h]=mask
            return a
        for j,q in enumerate(qs):
            eq(row(Q==q)-m[j],0)
        for (s,t),v in data[y].items():
            lo,hi=bands(v,e,scenario)
            c=row(T+Q+H<=t) if s=='E' else row(T<=t)
            le(c,hi)
            le(-c,-lo)
            if s=='P' and model=='B-':
                for j,q in enumerate(qs):
                    c=row((Q==q)&(T<=t))
                    le(c-m[j]*hi/100,0)
                    le(-c+m[j]*lo/100,0)
        if model=='B+':
            series=sorted((t,v[0]) for (s,t),v in data[y].items() if s=='P')
            ts,pp=zip(*series)
            plant=np.interp(ii,ts,np.maximum.accumulate(pp),left=0,right=100)
            for t,pt in zip(ii,plant):
                for j,q in enumerate(qs):
                    eq(row((Q==q)&(T<=t))-m[j]*pt/100,0)
    A,B,C,D=csr_matrix(A),np.array(B),csr_matrix(C),np.array(D)
    sol=linprog(np.zeros(dim),A,B,C,D,method='highs',options={'primal_feasibility_tolerance':1e-8})
    if sol.status==2:
        return None
    assert sol.success,sol.message
    err=max(np.max(A@sol.x-B),np.max(abs(C@sol.x-D)),-min(sol.x))
    assert err<=1e-6,err
    return sol.x[len(qs):].reshape(len(years),*Q.shape),ii,err


def threshold(data,years,model):
    if solve(data,years,0,model) is not None:
        return 0.,0.
    low,high=0.,100.
    while high-low>.01:
        e=(low+high)/2
        if solve(data,years,e,model) is None:
            low=e
        else:
            high=e
    return low,high


def main(state):
    data=load(state)
    assert len(data)==4
    audit(data,state)
    with open(state+'-scores.csv','w',newline='') as f,open(state+'-witness.csv','w',newline='') as g:
        out,wit=map(csv.writer,(f,g))
        out.writerow('first second scenario A Bminus Bplus Amin_lo Amin_hi Bmin_lo Bmin_hi'.split())
        wit.writerow('first second model year q planting_week extra_week mass max_error'.split())
        for years in [(y,) for y in data]+list(combinations(data,2)):
            key=(years[0],years[-1])
            for s in ('base','revised','drift','wide','narrow'):
                scores=[]
                for model,e in [('A',.5),('B-',2),('B+',2)]:
                    if model=='B+' and s!='base':
                        scores.append('')
                        continue
                    result=solve(data,years,e,model,s)
                    scores.append(int(result is not None))
                    if s=='base' and result is not None:
                        x,ii,err=result
                        for j,q,i,h in zip(*np.where(x>1e-10)):
                            wit.writerow([*key,model,years[j],q,ii[i],h,x[j,q,i,h],err])
                if s=='base':
                    assert scores[1]>=scores[2]
                    for model in ('A','B-'):
                        scores.extend(threshold(data,years,model))
                else:
                    scores+=['']*4
                out.writerow([*key,s,*scores])


if __name__=='__main__':
    main(sys.argv[1])
