"""Compare independent joint LP and test the algebraic characterizations."""
import numpy as np
import pandas as pd

g=np.loadtxt('joint_grid.txt')
joint=pd.read_csv('joint.csv').set_index(['idx','N','J'])
assert len(g)==len(joint)==72
errs=[]
for i,N,J,n,l1,l2,u1,u2 in g:
    r=joint.loc[i,N,J]
    errs.append([max(l1-r.lo,r.lo-l2,u1-r.hi,r.hi-u2,0),abs(l2-r.lo),abs(u1-r.hi)])
print('maximum bracket violation and absolute grid errors',*np.max(errs,axis=0))
assert np.max(errs)<1e-4

p=pd.read_csv('panel.csv')
z=pd.read_csv('bands.csv').query('scenario=="base"').merge(p,on=['idx','bin'])
rot=np.exp(-1j*np.deg2rad(z.normal.values))
m1=(z.waveA1Value.values+1j*z.waveB1Value.values)*rot
m2=(z.waveA2Value.values+1j*z.waveB2Value.values)*rot**2
x,y=m1.real,m1.imag
a,b=(1+m2.real)/2,m2.imag/2
r=np.hypot(a,b)
lo=(abs(x)>=r)|(abs(y-x*b/a)<=1-r*r/a)
hi=np.all([abs(np.sqrt(a)*y+k*b)<=np.sqrt(1-a)*(np.sqrt(a)+k*x) for k in [1,-1]],axis=0)
for tag,flag,gap in [('lower',lo,z.lo-(x+np.maximum(abs(x),r))/2),
                     ('upper',hi,(x+np.sqrt(a))/2-z.hi)]:
    print(tag,'tight count',sum(flag),'max error',abs(gap[flag]).max(),
          'strict count',sum(~flag),'min gap',gap[~flag].min(),'max gap',gap[~flag].max())
    z[tag+'_tight']=flag
    z[tag+'_gap']=gap
    print(z.loc[(~flag&(gap<=1e-6))|(flag&(abs(gap)>1e-6)),['idx','bin','normal',tag+'_gap']].to_string(index=False))
z[['idx','bin','normal','lower_tight','lower_gap','upper_tight','upper_gap']].to_csv('shortcut.csv',index=False)
print('both tight',sum(lo&hi),'max width',z.width.max())
