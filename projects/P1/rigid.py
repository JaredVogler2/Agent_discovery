"""Exact rank of the unwrapped hole patch in triangular basis coordinates."""
from itertools import combinations,product
from sympy import zeros

def radius(i,j):
    return max(abs(i),abs(j),abs(i+j))

sites=[p for p in product(range(-2,3),repeat=2) if 1<=radius(*p)<=2]
edges=[(i,j) for i,j in combinations(range(len(sites)),2)
       if radius(*(a-b for a,b in zip(sites[i],sites[j])))==1]
S=zeros(len(edges),2*len(sites))
for k,(i,j) in enumerate(edges):
    x,y=(a-b for a,b in zip(sites[i],sites[j]))
    for m,v in enumerate((2*x+y,x+2*y)):
        S[k,2*i+m]=v
        S[k,2*j+m]=-v
print(len(sites),len(edges),S.rank(),S.cols-S.rank())
assert S.rank()==2*len(sites)-3
