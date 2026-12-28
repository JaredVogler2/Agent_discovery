"""Design certificate for weighted passive twelfth contrasts."""
import csv
import numpy as np
from scipy.optimize import linprog

with open('design.csv') as f:
    spec={r['variable']:list(map(float,r['values'].split())) for r in csv.DictReader(f)}
L=np.array(spec['length'])
A,B=spec['range']
E,=spec['length_error']
HOT,COLD=spec['temperature']
G=.5*np.log(HOT/COLD)
C=1200/np.log(2)
H=C*4/(3*np.pi)*np.exp(-2*G)/(1+4*G/(3*np.pi))


def budget(d=spec['residual_length'][0]):
    return spec['reading'][0]+C*np.log((L-E)/(L-E-d))


def lower(a,b):
    z=a/(L+E)
    low=np.maximum(0,np.pi*z/(z+np.exp(G)*(1-z))-G)
    high=np.minimum(np.pi,np.pi*b/(L-E)+G)
    return np.where(b>=L-E,0,np.minimum(np.sin(low),np.sin(high))**3)


def emit(path,header,rows):
    with open(path+'.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)


def main():
    a=np.arange(A,B)
    matrix=H*G*lower(a[:,None],a[:,None]+1)
    M=matrix-2*budget()
    fit=linprog(np.r_[np.zeros(len(L)),-1.],
        A_ub=np.column_stack((-M,np.ones(len(M)))),b_ub=np.zeros(len(M)),
        A_eq=np.r_[np.ones(len(L)),0.][None,:],b_eq=[1],
        bounds=[(0,1)]*len(L)+[(None,None)],method='highs')
    assert fit.success
    w=fit.x[:-1]
    counts=np.floor(np.maximum(w,0)*10000).astype(int)
    counts[np.argmax(w)]+=10000-counts.sum()
    emit('weights','length budget unrounded numerator worst_single',zip(L,budget(),w,counts,M.min(axis=0)))
    v=counts/10000
    print('G H',G,H)
    print('unrounded',w,-fit.fun,'rounded',counts,(M@v).min())
    print('equal',M.mean(axis=1).min(),'longest',M[:,-1].min())
    emit('bins','left right lower margin',zip(a,a+1,matrix@v,M@v))
    for d in [.1,.2,.3,.5]:
        print('differential mm, double budget, margin',d,2*budget(d)@v,((matrix-2*budget(d))@v).min())


if __name__=='__main__': main()
