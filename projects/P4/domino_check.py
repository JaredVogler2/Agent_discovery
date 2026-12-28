"""Independent nested two-point interpolation for domino schedules."""
from fractions import Fraction as F
from math import prod

def days(m):
    h=m//2
    cells=[]
    if m%2:
        for j in range(h+1,0,-1):
            k=m+2*j
            cells.append((k,k-1))
            if j>1:cells.append((2*j-3,2*j-2))
        return m,cells
    for j in [*range(1,h+1,2),*reversed(range(2,h+1,2))]:
        cells.extend([(2*j-1,2*j),(m+2*j,m+2*j+1)])
    return m+1,cells

def reverse(probe,cells):
    a,b=zip(*cells)
    return a[-1],list(zip([b[-1],*a[-2:0:-1],probe],[*b[-2::-1],a[0]]))

def norm(t,cells):
    # Scale incoming contrast by the coefficient on each next path edge.
    weight=F(1)
    total=F(1)
    for a,b in cells:
        part=F(t-a,b-a)
        total+=weight*(abs(part)+abs(1-part))
        weight*=abs(part)
        t=b
    return total

for m in range(2,1025):
    t,c=days(m)
    assert sorted([t]+[i for pair in c for i in pair])==list(range(1,2*m+2))
    nums=[abs(x-a) for x,(a,b) in zip([t]+[b for a,b in c],c)]
    assert max(abs(x-(m+1)) for x in nums)<=6
    assert 0<=m*(m+1)-sum(nums)<=4
    if m<=32 or m in [64,128,256,512,1024]:
        s=norm(t,c)
        r=norm(*reverse(t,c))
        assert s>=prod(nums) and r>=2
        print(m,*(f'{float(x):.8f}' for x in [s/(2*(m+1)**m),r,s/r/m**m]))

