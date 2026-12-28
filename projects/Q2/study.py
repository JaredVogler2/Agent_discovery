from fit import *

frames=('translation','rigid','similarity','affine')
trials={'circle':dict(axes=(2,2)),'rotate':dict(angle=45),'strike315':dict(strike=315),
        'strike325':dict(strike=325),'origin-2':dict(offset=-2),'origin+2':dict(offset=2),
        'shallow':dict(depth=(1,8)),'deep':dict(depth=(4,16)),'azimuthal':dict(geo=True)}
networks=read()
summaries=[]
fits=[]
noiseless=[]

def run(design,frame,delete,mode='base',cap=None,**kwargs):
    net=networks[design]
    codes=net[0]
    y,A=system(net,frame,**kwargs)
    if mode=='base' and delete==0 and design!='all':
        assert solve(y*0,A)[1]<2e-8
        assert solve(A@np.arange(A.shape[2]),A)[1]<2e-8
        noisy=net[1]+1e-5*np.stack((np.sin(np.arange(len(y))),np.cos(np.arange(len(y)))),axis=1)
        pert=system((codes,noisy,net[2]),frame)
        noiseless.append([design,frame,*[support(y,A,t) for t in (1e-11,1e-9,1e-7)],support(*pert,1e-9)])
    if cap is not None:y*=40
    label=[design,frame,delete,mode]
    bounds=[]
    for drop in combinations(range(len(y)),delete):
        idx=[i for i in range(len(y)) if i not in drop]
        low,high,lp,beta=solve(y[idx],A[idx],cap)
        skipped=' '.join(codes[list(drop)])
        fits.append([*label,skipped,low,high,lp,' '.join(map(str,beta))])
        bounds.append((low,high,skipped))
    lower,_,omit_low=min(bounds)
    _,upper,omit_high=min(bounds,key=lambda z:z[1])
    if cap is None:
        minimum=2/upper
        maximum=2/lower if lower else float('inf')
        result='yes' if 40*lower>2 else 'no' if 40*upper<=2 else '?'
    else:
        minimum=maximum=''
        result='yes' if lower>2 else 'no' if upper<=2 else '?'
    summaries.append([*label,lower,upper,minimum,maximum,omit_low,omit_high,result])

def save(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

if __name__=='__main__':
    for design in ('peak','spread','near'):
        for frame in frames:
            for delete in (0,1,2,4):
                run(design,frame,delete)
        for frame in ('rigid','affine'):
            for mode,kwargs in trials.items():
                run(design,frame,2,mode,**kwargs)
        for cap in (0.05,0.2):
            run(design,'affine',2,'cap'+str(cap),cap)
    run('all','translation',0)
    save('support','design frame tol11 tol9 tol7 perturbed',noiseless)
    save('fits','design frame delete mode omitted LB UB lp coefficients',fits)
    save('thresholds','design frame delete mode LB UB slip_low slip_high omit_LB omit_UB separate40',summaries)
    print('subsets',len(fits),'summaries',len(summaries))
