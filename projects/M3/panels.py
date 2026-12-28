"""Enumerate H2 panels and solve deletion controls."""
import csv,itertools
import numpy as np
from scipy.optimize import linprog
from order import protected,known,one_turn

with open('lines.csv') as src:
    data=np.array(list(csv.reader(src))[1:],float)
wave,E,mult,A=data[:,4:].T
groups=[np.where(E==x)[0] for x in sorted(set(E))]
assert len(groups)==len(set(map(tuple,data[:,:2])))


def panel_pool():
    for triple in itertools.combinations(groups,3):
        for pairs in itertools.product(*(itertools.combinations(g,2) for g in triple)):
            ids=sorted(sum(pairs,()),key=wave.__getitem__)
            w=wave[ids]
            if np.any(2*np.diff(w)<.001*(w[1:]+w[:-1])):
                continue
            word=np.unique(E[ids],return_inverse=True)[1].tolist()
            yield tuple(sorted(ids)),w[-1],protected(word),''.join(map(str,word))


def population(a,b,tau,p):
    y=np.logaddexp((11000-E)/a,(11000-E)/b)
    k=tau*(wave/2.2)**(-p)
    F=A*mult/wave*np.exp(y-k)
    assert abs(np.log(F*wave/(A*mult))+k-y).max()<1e-12
    return y,F/F.max()


def compare(ids,y):
    ids=sorted(ids,key=wave.__getitem__)
    w,x,r=wave[ids],E[ids],y[ids]
    base=known(x,r)
    envelope=one_turn(x[None,:],r[None,:])[0]
    best=np.inf
    for p,q in itertools.product(np.arange(12,27,2)/10,repeat=2):
        # y - tau*k_p versus offset - beta*E - mu*k_q.
        H=np.column_stack((np.ones(len(x)),-x/10000,(w/2.2)**(-p),-(w/2.2)**(-q)))
        M=np.column_stack((np.vstack([H,-H]),-np.ones(len(x)*2)))
        sol=linprog([0,0,0,0,1],A_ub=M,b_ub=np.r_[r,-r],
                    bounds=[(None,None),(0,None),(0,3),(0,3),(0,None)],
                    options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
        assert sol.success
        if sol.fun<best:
            best=sol.fun
            params=[p,q,*sol.x[:4]]
    assert envelope-1e-7<=best<=base+1e-7
    return [base,envelope,best,*params]


def label(ids):
    return ' '.join(str(i+1) for i in sorted(ids))


def main():
    pool=list(panel_pool())
    options={}
    with open('panels.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow('case ids max_lambda protected word min_flux distance'.split())
        for name,args in [('primary',(1200,3000,1,1.8)),('dust',(1200,3000,2,2.2)),('closer',(1600,2400,1,1.8))]:
            y,F=population(*args)
            ranked=[]
            for ids,limit,ok,word in pool:
                ix=list(ids)
                dist=known(E[ix],y[ix])
                low=min(F[ix])
                out.writerow([name,label(ids),limit,int(ok),word,low,dist])
                ranked.append((-dist,-low,ids,limit,ok))
            ranked.sort()
            for cap in (2.8,4.8):
                for floor in (.01,.001,.05):
                    eligible=[row for row in ranked if row[3]<=cap and -row[1]>=floor]
                    secure=[row for row in eligible if row[4]]
                    print(name,cap,floor,len(eligible),len(secure),sum(-r[0]>.10 for r in secure),
                          *([-secure[0][0],-secure[0][1],label(secure[0][2])] if secure else []))
                    if name=='primary' and secure:
                        options[cap,floor]=secure[0][2]
    ids=next(options[k] for k in [(2.8,.01),(4.8,.01),(4.8,.001)] if k in options)
    y,F=population(1200,3000,1,1.8)
    print('winner',label(ids),F[list(ids)])
    groups=[[i for i in ids if E[i]==x] for x in sorted(set(E[list(ids)]))]
    with open('controls.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow('ids known envelope grid p q intercept beta_times_10000 tau mu'.split())
        for pick in [ids,*itertools.combinations(ids,5),*itertools.product(*groups)]:
            result=compare(pick,y)
            print(label(pick),result[:3])
            out.writerow([label(pick),*result])
    control=compare(ids,-E/1500)
    print('single',control[:3])
    assert max(map(abs,control[:3]))<1e-8


if __name__=='__main__':
    main()
