"""Enumerate all permutations. Verify extrema by exact nullspace."""
from design import matrix
from exact import weights
from itertools import permutations
from sympy import Matrix, Rational
import csv, math

def check(m,t,L):
    mat=Matrix(matrix(m,t))
    w,=mat.T.nullspace()
    assert all(w)
    assert abs(w[0])/sum(map(abs,w))==Rational(L)

with open('extrema.csv','w') as f:
    writer=csv.writer(f)
    writer.writerow(['m','total','kind','L','ties','epochs'])
    for m in range(2,5):
        lo=1
        hi=0
        count=0
        for t in permutations(range(1,2*m+2)):
            count+=1
            w=weights(m,t)
            L=abs(w[0])/sum(map(abs,w))
            if L<lo:
                lo,nlo,tlo=L,0,t
            if L>hi:
                hi,nhi,thi=L,0,t
            nlo+=L==lo
            nhi+=L==hi
        assert count==math.factorial(2*m+1)
        for tag,L,n,t in [('min',lo,nlo,tlo),('max',hi,nhi,thi)]:
            check(m,t,L)
            writer.writerow([m,count,tag,L,n,' '.join(map(str,t))])
