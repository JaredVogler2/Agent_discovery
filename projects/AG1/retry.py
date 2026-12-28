"""Numerical recheck for every joint-bin warning. Original table retained."""
import csv
from qc import panel
from joint import bound,setup,np
values={(idx,j):(z1,z2) for idx,_,_,ok,_,valid in panel() if ok for j,z1,z2,_ in valid}
with open('joint_bands.csv') as f:
    for row in csv.DictReader(f):
        if max(float(row[v]) for v in ('dualgap','atomerr'))<=1e-6:
            continue
        idx,N,J,j=[int(row[k]) for k in ('idx','N','J','bin')]
        m1,m2=values[idx,j]
        # quarter turn of the coordinate axes
        m1,m2=-1j*m1,-m2
        b=np.array([1.,m1.real,m1.imag,m2.real,m2.imag])
        system=setup(N-90,J-90)
        for k,label in [(1,'lo'),(-1,'hi')]:
            val,gap,err,status=bound(system,b,k)
            print(idx,N,J,j,label,status,'fraction',val,'change',val-float(row[label]),'gap',gap,'error',err)
