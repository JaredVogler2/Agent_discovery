from itertools import product
from dynamics import calc,design,np,csv,M,K,U,mu

def get_min(data,k):
    return np.flatnonzero(data[:,k]<=data[:,k].min()+1e-10)[0]

def rate_bounds(data,spm,d,X,n):
    B=60/spm
    T=data[:,4].max()
    peak=U+B*T/M+mu*np.pi*X/(2*B*min(d,1-d))
    deriv=(T*3.6/d+K*peak**2)/M+mu*X/2*(np.pi/(B*min(d,1-d)))**2
    margin=deriv*B/n
    return data[:,5]-margin,data[:,6]+margin

def report(data):
    v,p,a=[get_min(data,k) for k in (1,2,3)]
    return data[v,0],data[p,0],data[a,0],data[v,2]-data[p,2],data[a,2]-data[p,2]

def main():
    q1,q2,dq=design['q_start_stop_step']
    qs=np.linspace(q1,q2,round((q2-q1)/dq)+1)
    cells=[]
    worst=0
    with open('grid.csv','w') as gf,open('cells.csv','w') as cf:
        grid=csv.writer(gf,lineterminator='\n')
        result=csv.writer(cf,lineterminator='\n')
        grid.writerow('id spm d X h q V P A T min_node max_node ratio_upper'.split())
        result.writerow('id spm d X h qV qP qA penaltyV penaltyA'.split())
        for i,cell in enumerate(product(*(design[k] for k in ['spm','d','X','h'])),1):
            spm,d,X,h=cell
            rough=calc(*cell,qs,n=100)
            data=calc(*cell,qs,n=200)
            worst=max(worst,np.max(abs(rough[:,1:3]-data[:,1:3])))
            low,high=rate_bounds(data,spm,d,X,200)
            assert low.min()>0
            upper=np.maximum(high,high[0])/np.minimum(low,low[0])
            for row,bound in zip(data,upper):
                grid.writerow((i,*cell,*row,bound))
            r=report(data)
            result.writerow((i,*cell,*r))
            cells.append([i,*cell,*r,max(upper),max(data[:,1]-data[0,1]),max(data[:,2]-data[0,2])])
    arr=np.array(cells)
    best=cells[np.argmax(arr[:,8])]
    print('cases',len(cells)*len(qs),'max VP discrepancy',worst)
    print('max ratio upper, V excess, P excess',np.max(arr[:,10:],axis=0))
    print('offset mismatches V, A',sum(arr[:,5]!=arr[:,6]),sum(arr[:,7]!=arr[:,6]))
    print('at threshold V, A',sum(arr[:,8]>=.0001),sum(arr[:,9]>=.0001))
    for k in [8,9]:
        print('peak',k,*cells[np.argmax(arr[:,k])][:10])
    qs=np.arange(501)/1000
    fine=np.vstack([calc(*best[1:5],chunk,n=1000) for chunk in np.array_split(qs,16)])
    with open('refine.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('q V P A T min_node max_node'.split())
        w.writerows(fine)
    print('refined',best[0],*report(fine))

if __name__=='__main__':
    main()
