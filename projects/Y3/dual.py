"""Primal and dual check of the numerical last-grid LP basis."""
from mpmath import iv as I
I.dps=50
z=I.mpf(0)
h=I.mpf(1)/400
g=I.mpf(981)/100
def solve(A,b):
    rows=[list(row)+[I.mpf(value)] for row,value in zip(A,b)]
    for j,row in enumerate(rows):
        assert 0 not in row[j]
        pivot=row[j]
        rows[j]=[v/pivot for v in row]
        for k in range(len(rows)):
            if k!=j:
                t=rows[k][j]
                rows[k]=[a-t*b for a,b in zip(rows[k],rows[j])]
    return [row[-1] for row in rows]
def dot(a,b):
    return sum((p*q for p,q in zip(a,b)),z)
def features(x):
    c=I.cos(2*I.pi*x)
    s=I.sin(2*I.pi*x)
    return [I.mpf(1),c,s,x*c,x*s]
def regression(t):
    return [t,t*t/2,g*t**4/24]+features(5*t)

columns=list(zip(*(regression(j*h) for j in range(123))))
coeff=solve([[dot(a,b) for b in columns] for a in columns],[0,0,1,0,0,0,0,0])
weights=[dot(coeff,row) for row in zip(*columns)]
q=[h*h*sum((i+1-j)*weights[j] for j in range(i+1)) for i in range(121)]
assert all(0 not in v for v in q)
pos=[v if v>0 else z for v in q]
cols=[features(I.mpf(j)/80) for j in range(121)]
rhs=[dot(pos,col) for col in zip(*cols)]
basis=[44,45,71,72]
B=[cols[j] for j in basis]+[rhs]
primal=solve(zip(*B),[1,0,0,0,0])
dual=solve(B,[0,0,0,0,1])
assert all(v>0 for v in primal)
assert all(dot(dual,col)>0 for j,col in enumerate(cols) if j not in basis)
for endpoint in (primal[-1],dual[0]):
    assert I.mpf('0.0742796271')<endpoint<I.mpf('0.0742796272')
print('All primal variables and all inactive dual slacks strictly positive.')
print('Common support',basis)
print('Separation in meters between 0.0742796271 and 0.0742796272.')

