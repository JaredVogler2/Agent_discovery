"""Compare minimax radii for two classes of infinitesimal fields."""
import numpy as np
import csv
from geometry import angles,shapes,recover
from boundary import costs

errors=[0,.005,.02,.05]
dirs=[0,*angles] # 0 means no third reading

def save(name,seq):
    with open(name+'.csv','w') as f:
        writer=csv.DictWriter(f,list(seq[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(seq)

def summarize(table):
    L=min(x['boundary'] for x in table)
    E=min(x['equilibrium'] for x in table)
    bestL=min(table,key=lambda x:(round(x['boundary'],10),x['angle']))
    bestE=min(table,key=lambda x:(round(x['equilibrium'],10),x['angle']))
    side=min(x['boundary'] for x in table if x['angle'] in (90,270))
    diag=min(x['boundary'] for x in table if x['angle'] in (45,135,225,315))
    eSide=min(x['equilibrium'] for x in table if x['angle'] in (90,270))
    eDiag=min(x['equilibrium'] for x in table if x['angle'] in (45,135,225,315))
    a=min(x['equilibrium']/E for x in table if x['boundary']<=1.001*L)
    b=min(x['boundary']/L for x in table if x['equilibrium']<=1.001*E)
    joint=[(max(x['equilibrium']/E,x['boundary']/L),x['angle']) for x in table]
    j,d=min(joint)
    return dict(L_min=L,L_angle=bestL['angle'],L_side=side,L_diag=diag,E_min=E,E_angle=bestE['angle'],
                E_side=eSide,E_diag=eDiag,E_cost_of_L=a,L_cost_of_E=b,conflict=int(min(a,b)>=1.05),
                compromise=d,ratio=j)

def witness(shape,M):
    assert np.linalg.cond(M)<1e10
    dual=np.linalg.solve(M.T,[0,shape.volume,0])
    v=np.linalg.solve(M,np.where(dual<0,-1.,1.))
    assert abs(v[1]*shape.volume-sum(abs(dual)))<1e-8
    t=2*np.pi*np.arange(16384)/16384
    derivative=shape.basis(t,True)@v
    J=abs(shape.curve(t)[1])**2
    # J^5(1-|u_s|²) is trigonometric of degree <= 8n.
    c=.5*(8*shape.n*np.pi/len(J))**2
    for e in errors[1:]:
        f=J**5*(1-(derivative*e)**2)
        assert min(f)<0 or min(f)>c*max(abs(f))/(1-c)
    return [*v,float(max(abs(derivative)))]

def main():
    records=[]
    summary=[]
    diagnostics=[]
    for i,s in shapes():
        area,p,x,y=s.identities()
        estimates=[dict(costs(s,n,errors,dirs)) for n in (4096,16384)]
        err=max(abs(a-b) for d in dirs for a,b in zip(*(z[d] for z in estimates)))
        assert err<1e-5
        geom={}
        for d in dirs:
            points=[0,180]+([d] if d else [])
            M=s.basis(np.array([s.theta[t] for t in points]))
            geom[d]=(M,*[recover(M,s.volume,k) for k in (None,0,2)])
        diagnostics.append(dict(id=i,area_err=area,P_err=p,X_err=x,Y_err=y,volume=s.volume,refine=err,
                                max_condition=max(np.linalg.cond(geom[d][0]) for d in angles)))
        for j,e in enumerate(errors):
            group=[]
            for d in dirs:
                M,E,fp,fw=geom[d]
                scale=lambda cost: cost*e if np.isfinite(cost) else np.inf
                group.append(dict(id=i,error=e,angle=d,boundary=estimates[1][d][j],
                                  equilibrium=scale(E),fixed_P=scale(fp),fixed_Y=scale(fw)))
            records.extend(group)
            if e==0:continue
            stats=summarize(group[1:])
            M=geom[stats['E_angle']][0]
            p0,gx,gy,peak=witness(s,M)
            summary.append(dict(id=i,error=e,**stats,p=p0*e,v=gx*e,w=gy*e,max_slope=peak*e,within=int(peak*e<=1)))
    save('radii',records)
    save('summary',summary)
    save('checks',diagnostics)
    for e in errors[1:]:
        rows=[r for r in summary if r['error']==e]
        print('e',e,'conflicts',sum(r['conflict'] for r in rows[1:]),'within',sum(r['within'] for r in rows))
        if e==.02:
            for r in rows:
                print(r['id'],r['L_angle'],r['E_angle'],r['compromise'],
                      *[round(r[key],6) for key in ['E_cost_of_L','L_cost_of_E','ratio','max_slope']])
    for e in errors:
        print('circle',e,[(r['angle'],round(r['boundary'],8)) for r in records if r['id']==0 and r['error']==e and r['angle']<=90])
if __name__=='__main__':main()
