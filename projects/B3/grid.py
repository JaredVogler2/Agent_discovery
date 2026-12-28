"""Exact synthetic grid, no fit tolerances."""
from fractions import Fraction as Q
from itertools import combinations,product
from geometry import direct,local

def boxes():
    for s in combinations(range(3,13),3):
        for add in product((0,1),repeat=6):
            data=[(t,t+add[i],s[i],s[i]+add[i+3]) for i,t in enumerate((2,4,6))]
            if all(X<y for x,X,y,Y in data) and data[0][3]<s[1] and data[1][3]<s[2]:
                yield data

def run():
    z=(Q(5,4),Q(3,2),Q(2),Q(3),Q(4))
    powers=[{j:b**j for j in range(2,14)} for b in z]
    n=0
    counts={}
    for data in boxes():
        n+=1
        encoded=[[[p[t] for t in row] for row in data] for p in powers]
        for a,b in ((2,2),(4,4),(2,5),(4,16)):
            mask=''
            for test in encoded:
                ok=local(test,a,b)
                assert ok==direct(test,a,b),(test,a,b,ok)
                mask+=str(int(ok))
            assert '0' not in mask.strip('0'),(data,a,b,mask)
            counts[mask]=counts.get(mask,0)+1
    print('boxes',n,'decisions',20*n)
    print('z',*z)
    for key,v in sorted(counts.items()): print(key,v)

if __name__=='__main__':
    run()
