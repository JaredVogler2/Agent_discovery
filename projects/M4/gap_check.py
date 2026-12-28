"""Upper construction and exact 15-vertex lower example. Standard library."""
from itertools import combinations,product

def refine(I,d):
    a,b=I
    m=(d+1)//2
    def small(l,h):
        return [(i,min(i+m-1,h)) for i in range(l,h+1,m)]
    if b-a+1<=2*d:return small(a,b)
    return small(a,a+d-1)+[(a+d,b-d)]+small(b-d+1,b)

def promise(A,B,d):
    return A[1]-B[0]<d or B[1]-A[0]<d

def good(X,Y,d):
    for (a,b),(l,h) in product(X,Y):
        if (b-l>=d and a<=h) or (h-a>=d and l<=b):return False
    return True

intervals=[(i,j) for i in range(17) for j in range(i,17)]
for d in range(1,7):
    n=0
    for A,B in product(intervals,repeat=2):
        if not promise(A,B,d):continue
        X,Y=refine(A,d),refine(B,d)
        assert max(len(X),len(Y))<=5 and good(X,Y,d)
        n+=1
    print('threshold',d,'pairs',n)

V=[(i,20+i) for i in range(3)]+[(-20,2),(20,40)]
edges=list(product(range(3),(3,4)))
for i,(a,b) in enumerate(V[:]):
    for leaf in [(a,a+3),(b-3,b)]:
        edges.append((i,len(V)))
        V.append(leaf)
for i,j in edges:
    assert promise(V[i],V[j],4)
    assert good(refine(V[i],4),refine(V[j],4),4)
for i,I in enumerate(V):print(i,I,refine(I,4))

# Leaves can always be refined to singletons with four symbols.
def possible(i):
    a,b=V[i]
    leaves=[(u,u) for x,y in edges if x==i and y>=5 for u in range(V[y][0],V[y][1]+1)]
    for m in range(4):
        for cuts in combinations(range(a+1,b+1),m):
            boundaries=(a,*cuts,b+1)
            book=[(l,r-1) for l,r in zip(boundaries,boundaries[1:])]
            if good(book,leaves,4):yield book

options=[list(possible(i)) for i in range(5)]
print('leaf-compatible',list(map(len,options)))
def compatible(i,book):
    return {j for j,other in enumerate(options[i]) if good(book,other,4)}
def patterns(i):
    return [[compatible(j,book) for j in range(3)] for book in options[i]]
left,right=patterns(3),patterns(4)
survive=sum(all(a&b for a,b in zip(x,y)) for x,y in product(left,right))
print('four-symbol hub pairs',len(left)*len(right),'feasible',survive)
assert not survive
