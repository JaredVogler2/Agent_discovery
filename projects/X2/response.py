"""Profile the local clock derivative in the coordinate supremum norm."""
from check import models
from geometry import solar,axes,spin
import csv
import numpy as np
from scipy.optimize import linprog


def fit(A,b):
    basis=np.linalg.svd(A,full_matrices=False)
    U,s,_=basis
    assert min(s)>1.e-11
    # Orthogonal projection removes the known nuisance component first.
    y=b-U@(U.T@b)
    lower=np.linalg.norm(y)/np.sqrt(len(y))
    if lower<1e-14:
        return float(np.max(abs(y))),float(lower)
    y=y/lower
    c=np.r_[np.zeros(U.shape[1]),1.]
    G=np.column_stack((np.vstack((U,-U)),-np.ones(2*len(y))))
    sol=linprog(c,A_ub=G,b_ub=np.r_[y,-y],bounds=(None,None),method='highs')
    assert sol.success
    value=np.max(abs(y-U@sol.x[:-1]))*lower
    assert lower*(1-1e-8)<=value<=np.max(abs(y))*lower*(1+1e-8)
    assert abs(value/lower-sol.fun)<1e-6
    return value,lower


def response(spec,T,a,times):
    A=[]
    b=[]
    frozen=[]
    for i,t in enumerate(times+[0]):
        v,vd=solar(spec,a,t+(420 if i<6 else 0))
        s=np.array(T*v,dtype=float)
        x,y,z=s
        J=-100/z*np.array([[1,0,-x/z],[0,1,-y/z]])
        rotation=np.array([[0,z,-y],[-z,0,x],[y,-x,0]])
        A.extend(np.column_stack((J@rotation,J*(-z/100))))
        b.extend(J@np.array(T*vd,dtype=float) if i<6 else [0.,0.])
        frozen.extend(J@np.cross(-float(spin)*np.array(T[:,2],dtype=float),s))
    A,b,frozen=map(np.asarray,(A,b,frozen))
    U=np.array(T*axes[2,:].T,dtype=float)
    plumb=np.column_stack((A[:,:3]@U,A[:,3:]))
    return [*fit(A[:12],b[:12]),*fit(plumb[:12],b[:12]),*fit(A,b),fit(A[:12],frozen[:12])[0]]


def main():
    with open('geometry.csv') as f:
        records=list(csv.DictReader(f))
    with open('response.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('case model free lower plumb lower_p anchor lower_a frozen'.split())
        for args in models():
            case,spec,T,a,times,_=args
            row=records[case]
            if row['eligible']=='1':
                values=response(spec,T,a,times)
                if row['anchor']!='1':
                    values[4:6]=['','']
                w.writerow([case,spec[0],*values])
    with open('response.csv') as f:
        responses=list(csv.DictReader(f))
    for model in ['circle','ellipse']:
        eligible=[x for x in records if x['model']==model and x['eligible']=='1']
        rows=[x for x in responses if x['model']==model]
        gaps=[float(x['gap']) for x in eligible]
        print(model,'eligible',len(rows),'of',len(records)//2,'ambiguous',sum(int(x['ambiguous']) for x in eligible),
              'anchor',sum(int(x['anchor']) for x in eligible))
        print('finite gap min/median/max mm',*(f'{x:.8g}' for x in np.quantile(gaps,[0,.5,1])))
        print('frozen gap max',max(float(x['frozen']) for x in eligible))
        if model=='circle':
            valid=[x for x in eligible if x['clock_error']]
            print('exact solves',len(valid),'maxima',*(f"{k}={max(float(x[k]) for x in valid):.5g}" for k in ('clock_error','pose_error','tip_error','fit_error')))
        med={}
        for key in ('free','plumb','anchor','frozen'):
            values=[float(x[key]) for x in rows if x[key]]
            med[key]=np.median(values)
            print(key,'min/median/max mm/s',*(f'{x:.7g}' for x in np.quantile(values,[0,.5,1])))
        print('plumb/free anchor/free',*(f'{med[x]/med["free"]:.6g}' for x in ['plumb','anchor']))


if __name__=='__main__':
    main()
