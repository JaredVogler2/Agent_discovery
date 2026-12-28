"""Registered determinant audit of three-point counterrotation schedules."""
import itertools
import numpy as np
from math import pi

for rho in (.25,.5,.75,.9):
    target=3*np.sqrt(3)*(1-rho**2)/(1+rho**3)
    winners=[]
    diffs=[]
    for trip in itertools.combinations(range(12),3):
        x=np.exp(2j*pi*np.array(trip)/12)
        y=x.conjugate()
        values=[]
        for j in range(3):
            d=rho*np.exp(2j*pi*(sum(trip)/12+j)/3)
            b=d.conjugate()
            r=(1+b*x)/(1+d*y)
            vol=abs(np.linalg.det(np.column_stack([np.ones(3),x,-r*y])))
            predicted=abs(np.prod([u-v for u,v in itertools.combinations(x,2)])*(1-b*d)/np.prod(x+d))
            diffs.append(abs(vol-predicted))
            values.append(vol)
        assert min(values)<=target+1e-10
        if abs(min(values)-target)<1e-10:
            winners.append(trip)
    assert winners==[(j,j+4,j+8) for j in range(4)] and max(diffs)<1e-10
    print(rho,len(diffs),round(target,9),len(winners))
