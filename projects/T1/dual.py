"""Compressed dual using interval prices, with an integer verification for the resulting lower bound."""
import csv
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from bound import sweep

def jobs(matrix):
    delta=matrix[:-1,1:]-matrix[1:,1:]-matrix[:-1,:-1]+matrix[1:,:-1]
    assert np.min(delta)>=0 and delta.sum()==matrix[0,-1]
    return [(int(a),int(b)+1,int(delta[a,b])) for a,b in zip(*np.nonzero(delta))]

class LP:
    def __init__(self):
        self.bounds=[]
        self.cost=[]
        self.val=[]
        self.r=[]
        self.c=[]
        self.b=[]
    def var(self,low=0,high=1,cost=0):
        self.bounds.append((low,high))
        self.cost.append(cost)
        return len(self.cost)-1
    def le(self,terms,rhs=0):
        for j,v in terms:
            self.r.append(len(self.b))
            self.c.append(j)
            self.val.append(v)
        self.b.append(rhs)
    def run(self):
        A=coo_matrix((self.val,(self.r,self.c)),shape=(len(self.b),len(self.cost))).tocsr()
        sol=linprog(self.cost,A_ub=A,b_ub=self.b,bounds=self.bounds,method='highs')
        assert sol.success,sol.message
        # Any nonpositive multipliers of the <= constraints bound
        # the minimum below after minimizing residual cost on the box.
        D=10**6
        y=[min(0,round(float(z)*D)) for z in sol.ineqlin.marginals]
        r=[D*x for x in self.cost]
        for i,j,v in zip(self.r,self.c,self.val):r[j]-=v*y[i]
        lb=sum(v*b for v,b in zip(y,self.b))
        lb+=sum(min(v*a,v*b) for v,(a,b) in zip(r,self.bounds))
        sol.ceiling=-lb
        return sol

def dual(tasks,n,H,Q):
    lp=LP()
    m=[lp.var(-1,1) for _ in range(n)]
    h=[lp.var(0,2,H) for _ in range(n)]
    for t in range(n+1):
        terms=[(lp.var(0,2,Q),-1)]
        if t:terms.append((m[t-1],1))
        if t<n:terms.append((m[t],-1))
        lp.le(terms)
    for s,group in zip([1,-1],tasks):
        cache={}
        def price(a,b):
            if (a,b) in cache:return cache[a,b]
            z=cache[a,b]=lp.var()
            if b-a==1:
                lp.le([(z,1),(h[a],-1),(m[a],-s)])
            else:
                k=1<<((b-a-1).bit_length()-1)
                lp.le([(z,1),(price(a,a+k),-1)])
                lp.le([(z,1),(price(b-k,b),-1)])
            return z
        for i in range(n):price(i,i+1)
        for a,b,count in group:lp.cost[price(a,b)]-=count
    sol=lp.run()
    return -sol.fun,sol.x[m],sol.x[h],sol.ceiling

def certify(tasks,m,h,H,Q,D=10**6):
    mu=[int(round(D*x)) for x in m]
    hh=[max(abs(y),int(round(D*p))) for y,p in zip(mu,h)]
    assert max(map(abs,mu))<=D
    value=-H*sum(hh)-Q*sum(max(0,x-y) for x,y in zip([0]+mu,mu+[0]))
    for sign,group in zip([1,-1],tasks):
        u=[min(D,y+sign*x) for x,y in zip(mu,hh)]
        value+=sum(weight*min(u[a:b]) for a,b,weight in group)
    return value,mu,hh

def run(x,c,H,Q):
    tasks=[jobs(sweep(sign*x,c)) for sign in (1,-1)]
    opt,m,h,upper=dual(tasks,len(x),H,Q)
    val,mu,hh=certify(tasks,m,h,H,Q)
    return opt,val,mu,hh,upper

def panel():
    net=np.loadtxt('net.csv',delimiter=',',skiprows=1,dtype=np.int64)
    x=net[:,2:].T
    bounds={}
    with open('prices.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('scale H t mu h'.split())
        for scale,H in ((100,120),(125,120),(200,120),(100,240),(100,60)):
            c=(net[:,1]*scale+99)//100
            opt,val,m,h,upper=run(x,c,H,20)
            writer.writerows([scale,H,i,p,v] for i,(p,v) in enumerate(zip(m,h)))
            print(scale,H,opt,val,upper,flush=True)
            assert val<=upper
            bounds[scale,H]=(val,upper)
    for (s,t),(v,u) in bounds.items():
        for (z,k),(a,b) in bounds.items():
            if z>=s and k>=t:assert u>=a

def direct(x,c,H,Q):
    # Original time-expanded model. Split signed variables into nonnegative pairs.
    n,k=x.shape
    lp=LP()
    stock=[[lp.var(0,int(C)) for C in c]+[lp.var(0,Q)] for t in range(n+1)]
    for t in range(n):
        pairs=[(lp.var(0,H),lp.var(0,H)) for j in range(k+1)]
        lp.le([(p,1) for pair in pairs for p in pair],H)
        for i in range(k+1):
            d=int(x[t,i]) if i<k else 0
            terms=[(stock[t+1][i],1),(stock[t][i],-1),
                   (lp.var(0,abs(d)+H+max(max(c),Q),1),-1),
                   (lp.var(0,abs(d)+H+max(max(c),Q),1),1)]
            if i<k:terms.extend([(pairs[i][0],1),(pairs[i][1],-1)])
            else:
                for a,b in pairs:terms.extend([(a,-1),(b,1)])
            for sign in (1,-1):lp.le([(p,q*sign) for p,q in terms],d*sign)
    return lp.run().fun

def test():
    count=0
    for seq in product([-3,0,3],repeat=4):
        x=np.array(seq).reshape(2,2)
        for h in (1,2):
            c=[1,2]
            v=direct(x,c,h,1)
            _,lo,_,_,hi=run(x,c,h,1)
            assert lo==hi and abs(v-lo/10**6)<1e-7
            count+=1
    for k in range(12):
        x=np.array([[(i*13+t*17+k*t*t)%11-5 for i in range(3)] for t in range(7)])
        c=[1,2,3]
        v=direct(x,c,4,2)
        _,lo,_,_,hi=run(x,c,4,2)
        assert abs(v-lo/10**6)<1e-6 and abs(v-hi/10**6)<1e-6
        count+=1
    print('direct LP checks',count,flush=True)

if __name__=='__main__':
    test()
    panel()
