"""Finite-height ordered events. All inputs use hundredths °C, integer comparisons."""
import numpy as np
from z3 import And,Or,Not,SolverFor,Int,sat,unsat,BoolVal,is_true

N=65
M=67
indices=range(N-8)
settings={'primary':(2,10,False),'full':(1,10,False),'sparse':(4,10,False),
          'zero':(2,0,False),'endpoint':(2,10,True)}

def restart(end):
    return [4] if end else range(1,5)

def detect(t,end=False,scale=1):
    p=j=k=None
    for i in indices:
        low=all(t[i]-t[i+d]<=50*d*scale for d in range(1,9))
        high=all(t[i]-t[i+d]>75*d*scale for d in restart(end))
        if low and p is None:p=i
        elif high and p is not None and j is None:j=i
        elif low and j is not None:
            k=i
            break
    return p,j,k

def admissible(t,grid,step,error,scale):
    return (all(abs(a-b)<=350*scale for a,b in zip(t,t[1:])) and
            all(abs(t[i]-scale*grid[i])<=error*scale for i in range(0,N,step)))

def report(t,end=False,scale=1):
    return int(detect(t,end,scale)[2] is not None)

def closure(t,step,err):
    # D[i,j] bounds T[j]-T[i]. Index N is the fixed reference.
    d=np.full((N+1,N+1),10**7,dtype=np.int64)
    np.fill_diagonal(d,0)
    for i in range(N-1):d[i,i+1]=d[i+1,i]=350
    for i in range(0,N,step):
        d[N,i]=t[i]+err
        d[i,N]=-t[i]+err
    for i in range(N+1):
        d=np.minimum(d,d[:,i,None]+d[None,i,:])
        if (d.diagonal()<0).any():return None
    return d

def test(t,step,error,end):
    line=[(step-i%step)*t[i-i%step]+(i%step)*t[min(64,i-i%step+step)] for i in range(N)]
    row=dict(full_ref=report(t,end),line=report(line,end,step),
             ref_cap=int(admissible(t,t,step,error,1)),line_cap=int(admissible(line,t,step,error,step)))
    D=closure(t,step,error)
    witnesses={}
    if D is None:
        assert not row['ref_cap'] and not row['line_cap']
        return dict(row,status='infeasible'),witnesses
    s=SolverFor('QF_IDL')
    X=[Int('x%d'%i) for i in range(N)]
    for i,x in enumerate(X):
        s.add(x<=int(D[N,i])*M,x>=-int(D[i,N])*M)
        if i:
            s.add(x-X[i-1]<=350*M,X[i-1]-x<=350*M)
    def atom(i,j,k):
        if D[j,i]<=k:return True
        if -D[i,j]>k:return False
        return X[i]-X[j]<=k*M
    prefix=[[],[],[]]
    state=[BoolVal(False)]*3
    fixed=0
    for i in indices:
        p=[atom(i,i+d,50*d) for d in range(1,9)]
        r=[atom(i,i+d,75*d) for d in restart(end)]
        universalP=all(a is True for a in p)
        universalR=all(a is False for a in r)
        if fixed in (0,2) and universalP:fixed+=1
        elif fixed==1 and universalR:fixed+=1
        low=And(*p)
        high=Not(Or(*r))
        a,b,c=state
        state=[Or(a,low),Or(b,And(a,high)),Or(c,And(b,low))]
        for u,x in zip(prefix,state):u.append(x)
    row['fixed']=int(fixed==3)
    def query(form):
        s.push()
        s.add(form)
        status=s.check()
        assert status in (sat,unsat)
        ans=None
        if status==sat:
            model=s.model()
            ans=[model.eval(x).as_long() for x in X]
            assert admissible(ans,t,step,error,M)
        s.pop()
        return ans
    for kind,form in [('yes',state[-1]),('no',Not(state[-1]))]:
        ans=query(form)
        if ans is not None:
            assert report(ans,end,M)==int(kind=='yes')
            witnesses[kind]=ans
    assert witnesses
    row['status']='ambiguous' if len(witnesses)==2 else ('double' if 'yes' in witnesses else 'absent')
    assert not row['fixed'] or row['status']=='double'
    for col,valid in [('full_ref','ref_cap'),('line','line_cap')]:
        if row[valid]:assert ('yes' if row[col] else 'no') in witnesses
    if row['status']=='double':
        for j,name in [(0,'first'),(2,'second')]:
            for side in ['min','max']:
                witness=witnesses['yes']
                point=detect(witness,end,M)[j]
                lo,hi=(0,point) if side=='min' else (point,56)
                while lo<hi:
                    mid=(lo+hi)//2
                    form=prefix[j][mid]
                    candidate=query(form if side=='min' else Not(form))
                    if (candidate is None)==(side=='min'):
                        lo=mid+1
                    else:
                        hi=mid
                    if candidate is not None:witness=candidate
                assert detect(witness,end,M)[j]==lo
                row[name+'_'+side]=6000+250*lo
                witnesses[name+'_'+side]=witness
    return row,witnesses
