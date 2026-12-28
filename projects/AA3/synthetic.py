from grid import patterns,np,Counter
from solve import solve
from itertools import product,permutations


def check(a,b,r):
    data=Counter()
    for (_,_,l,h,_),n in patterns(a,b,r).items():
        data[l,h]+=n
    score,edges,upper=solve(data)
    # All weights nonnegative. Every partial match extends to a full permutation
    # after adding missing labels as zeros. Independent direct pixel enumeration.
    k=int(max(a.max(),b.max()))
    costs=[]
    for m in permutations(range(1,k+1)):
        total=0
        for i,j in np.ndindex(a.shape):
            t=np.s_[max(0,i-r):i+r+1,max(0,j-r):j+r+1]
            total+=bool({m[u-1] for u in a[t].flat}&set(b[t].flat))
        costs.append(total)
    assert score==max(costs)<=upper
    return a.size-score


a=np.tile(np.repeat([1,2],[10,10]),(10,1))
b=np.tile(np.repeat([1,2],[14,6]),(10,1))
loss=[check(a,b,r) for r in range(3)]
assert loss==[40,20,0]
print('split shifted four columns, mask loss 0, one-to-one loss',loss)
# Two points support all four edges. A third point requires (1,1).
test={((1,2),(1,2)):2,((1,),(1,)):1}
u=solve(test,True)[0]
v=solve(test)[0]
print('three points, summed credit',u,'covered',v)
assert (u,v)==(5,3)
for pair in product(range(1,3),repeat=8):
    a,b=np.reshape(pair,(2,2,2))
    for r in (0,1): check(a,b,r)
rng=np.random.default_rng(4129)
for _ in range(100):
    a,b=rng.integers(1,4,(2,3,3))
    for r in (0,1): check(a,b,r)
print('512 binary and 200 ternary comparisons passed')
