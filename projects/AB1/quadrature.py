"""Gauss reconstruction from the specified shape, without input polynomial coefficients."""
import csv
from mpmath import mp
mp.dps=70
t,w=mp.gauss_quadrature(18,'legendre')
knots=[mp.mpf(i)/16 for i in (0,1,3,4,12,13,15,16)]
grid=[]
for l,r in zip(knots,knots[1:]):
    for v,b in zip(t,w):
        x=(r+l+v*(r-l))/2
        u=x-mp.mpf('.5')
        s=min(1,4*min(x,1-x))
        z=8*min(x,1-x)-mp.mpf('.5')
        grid.append((x,u,b*(r-l)/2,s*s*(3-2*s),16*z*z*(1-z)**2 if 0<z<1 else 0))
def moment(k,col):
    return mp.fsum(p*u**k*row[col] for x,u,p,*row in grid)
a,b=mp.lu_solve(mp.matrix([[moment(i+j,1) for j in [1,3]] for i in [1,3]]),
                mp.matrix([moment(i+1,0) for i in [1,3]]))
assert abs(a-mp.mpf(1438635438)/32633821)<1e-60
assert abs(b+mp.mpf(870759936)/2966711)<1e-60
worst=0
rows=list(csv.DictReader(open('rounded.csv')))
for row in rows:
    y=mp.mpf(row['y'])
    e=mp.mpf(row['epsilon'])
    for label,sign in [('plus',1),('minus',-1)]:
        total=0
        for x,u,p,s,g in grid:
            F=s+sign*e*u*(s-g*(a+b*u*u))
            total+=p*F*2*((y-x+mp.mpf('.1'))**mp.mpf('2.5')-(y-x-mp.mpf('.1'))**mp.mpf('2.5'))
        X=mp.mpf('.5')+mp.sqrt(total/moment(0,0)-mp.mpf('.05')-mp.mpf('.05')**2/3)
        worst=max(worst,abs(X-mp.mpf(row[label])))
print(len(rows)*2,'crossings. Worst absolute discrepancy',mp.nstr(worst,6))
assert worst<mp.mpf('1e-35')
