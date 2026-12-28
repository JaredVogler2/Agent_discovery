"""Direct orbital coordinates and altitude test, using a scalar Kepler solve."""
import pandas as pd
import numpy as np
from scipy.optimize import brentq
from numpy import sin,cos,arctan2,pi,sqrt
data=pd.read_csv('inputs.csv')
for model,rows in data[data['index']<6].groupby('model'):
    L=np.deg2rad(rows.L.to_numpy())
    i,lat,peri=np.deg2rad([23.44,35,282.94])
    tilt=np.deg2rad(rows.tilt.to_numpy())
    e=0 if model=='circle' else .0167
    E0=arctan2(sqrt(1-e*e)*sin(L-peri),e+cos(L-peri))
    t=rows.nominal.to_numpy()+420
    H=arctan2(cos(i)*sin(L),cos(L))+2*pi*t/86164
    def shadow(dt):
        M=E0-e*sin(E0)+2*pi*(t+dt)/(365.256*86400)
        E=np.array([brentq(lambda x:x-e*sin(x)-m,m-.1,m+.1,xtol=1e-15) for m in M])
        angle=peri+arctan2(sqrt(1-e*e)*sin(E),cos(E)-e)
        ra=arctan2(cos(i)*sin(angle),cos(angle)*1.)
        dec=np.arcsin(sin(i)*sin(angle))
        def up(h):return sin(lat)*sin(dec)+cos(lat)*cos(dec)*cos(ra-h)
        east=cos(dec)*sin(ra-H)
        north=cos(lat)*sin(dec)-sin(lat)*cos(dec)*cos(ra-H)
        depth=cos(tilt)*up(H)-sin(tilt)*north
        y=cos(tilt)*north+sin(tilt)*up(H)
        return np.column_stack([30-100*east/depth,-20-100*y/depth]),(depth>=.30)&(up(H+2*pi*dt/86164)>=sin(pi/12))
    P,a=shadow(0)
    Q,b=shadow(600)
    valid=(a&b).reshape(-1,6).all(axis=1)
    assert np.max(abs(P-rows[['x','y']].to_numpy())[np.repeat(valid,6)])<1e-8
    errors=np.max(abs(P-Q).reshape(-1,12),axis=1)[valid]
    print(model,len(valid),len(errors),sum(errors<=.1),round(np.max(errors),8))
