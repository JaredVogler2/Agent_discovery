from moments import np,solve,mem,matrix
from qc import panel
import csv
from collections import Counter

def run():
    heads=[180,225,270,315]
    designs=[('base',1,0),('mixed',.99,0),('minus',1,-5),('plus',1,5)]
    status=Counter()
    scores={}
    checks=[]
    with open('bands.csv','w') as bf,open('atoms.csv','w') as af,open('power.csv','w') as pf:
        bands,atoms,power=[csv.writer(f,lineterminator='\n') for f in (bf,af,pf)]
        labels='net scalar_lo lo mem hi scalar_hi width'.split()
        bands.writerow(['scenario','idx','normal','bin','weight',*labels,'mem_error','dual_gap','atom_error','low_status','high_status'])
        atoms.writerow('idx normal bin sign p X Y'.split())
        power.writerow(['scenario','idx','time','normal',*labels])
        for idx,t,r,ok,detail,valid in panel():
            if not ok:
                continue
            total=sum(z[-1] for z in valid)
            for label,mix,offset in designs:
                for N in heads:
                    normal=N+offset
                    rot=np.exp(-1j*np.deg2rad(normal))
                    agg=np.zeros(len(labels))
                    for j,g1,g2,W in valid:
                        w=W/total
                        m1,m2=mix*g1*rot,mix*g2*rot**2
                        M=matrix(m1,m2)
                        x,a=M[0,1],M[1,1]
                        estimate,memerr=mem(m1,m2)
                        low,high=sols=[solve(M,k) for k in (1,-1)]
                        lo,hi=low[0],high[0]
                        gap=max(low[1],high[1])
                        err=max(low[2],high[2])
                        for sign,sol in zip((1,-1),sols):
                            status[sol[-1]]+=1
                            if label=='base':
                                for p,(_,X,Y) in sol[3]:
                                    atoms.writerow([idx,normal,j,sign,p,X,Y])
                        row=np.array([x,(x+max(abs(x),a))/2,lo,estimate,hi,(x+np.sqrt(a))/2,hi-lo])
                        bands.writerow([label,idx,normal,j,w,*row,memerr,gap,err,low[-1],high[-1]])
                        checks.append([memerr,gap,err,max(0,-np.diff(row[1:-1]).min())])
                        agg+=w*row
                    power.writerow([label,idx,t,normal,*agg])
                    scores.setdefault((label,N),[]).append(agg)
    print('solver status',status)
    print('maximum mem error, objective gap, atom error, monotonicity violation')
    print(*np.max(checks,axis=0))
    print('count above 1e-6',*np.sum(np.array(checks)>1e-6,axis=0))
    for label,mix,off in designs:
        print(label)
        widths=[]
        for N in heads:
            data=np.array(scores[label,N])
            W=data[:,-1]
            widths.append(W)
            print(N+off, len(W), 'net scalar_lo lo mem hi scalar_hi width medians',
                  *np.median(data,axis=0),'range',min(W),max(W))
        print('paired width median',np.median(widths[0]-widths[2]))

if __name__=='__main__':
    M=matrix(0j,0j)
    for sign,target in [(1,.25),(-1,2**(-1.5))]:
        sol=solve(M,sign)
        assert abs(sol[0]-target)<1e-8 and sol[2]<1e-6
    run()
