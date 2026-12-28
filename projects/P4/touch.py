"""Post hoc exact closure of nonzero-width brackets via tight rows."""
import csv
from design import Q,matrix,schedule
from scipy.optimize import linprog
from sympy import Matrix, eye

def close(m,t,P,B,lo,hi):
    A=matrix(m,t)
    y=[P]+[0]*(len(A)-1)
    rows=[r+[-1] for r in A]+[[-v for v in r]+[-1] for r in A]
    rhs=y+[-v for v in y]
    for i in range(m,2*m):
        for sign in [-1,1]:
            rows.append([sign*int(j==i) for j in range(2*m+1)])
            rhs.append(2*B)
    result=linprog([0]*(2*m)+[1],rows,rhs,bounds=(None,None),
                   method='highs-ds',options={'primal_feasibility_tolerance':1e-10,
                                              'dual_feasibility_tolerance':1e-10})
    assert result.success
    # lower bound already certified by stress.py, try to hit it.
    tight=[i for i,r in enumerate(result.slack) if abs(r)<1e-7]
    M=Matrix([rows[i] for i in tight])
    idx=M.T.rref()[1]
    x=Matrix([rows[tight[i]] for i in idx]).inv()*Matrix([rhs[tight[i]] for i in idx])
    assert all(z<=b for z,b in zip(Matrix(rows)*x,rhs))
    assert x[-1]==lo<=hi
    return str(x[-1])

with open('stress.csv') as f:
    for r in csv.DictReader(f):
        if r['low_ms']==r['high_ms']: continue
        m=int(r['m'])
        k=r['schedule']
        P=int(r['P_ms'])
        B=int(r['cap_ms_day'])
        print(m,k,P,B,close(m,schedule(m,k),P,B,Q(r['low_ms']),Q(r['high_ms'])))
