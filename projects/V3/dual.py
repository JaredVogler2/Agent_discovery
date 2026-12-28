"""Dual LP on month weights, independent of primal monthly fit."""
import numpy as np
import pandas as pd
from scipy.optimize import linprog

normal=pd.read_csv('normal.csv')
interval=pd.read_csv('intercepts.csv')
panel=pd.read_csv('bounds.csv')
for plant,rows in panel[panel.screen=='qualified'].groupby('plant'):
    mod=interval[interval.plant==plant].set_index(['epa','unit'])
    data=normal[normal.plant==plant]
    def array(col):
        return data.pivot(index='ym',columns=['epa','unit'],values=col).reindex(
            index=rows.ym,columns=mod.index).fillna(0).to_numpy()
    heat=array('heat').sum(axis=1)
    assert min(heat)>0
    X=array('hours')/heat[:,None]
    y=1-(array('energy')@mod.b.to_numpy())/heat
    target=y-X@((mod.upper+mod.lower).to_numpy()/2)
    width=(mod.upper-mod.lower).to_numpy()/2
    single=np.maximum(abs(target)-X@width,0)
    # Maximize z.target - width.|X' z| for ||z||_1 <= 1.
    M=np.column_stack([X.T,-X.T])
    k,n=M.shape
    A=np.vstack([np.column_stack([M,-np.eye(k)]),
                    np.column_stack([-M,-np.eye(k)]),np.r_[np.ones(n),np.zeros(k)]])
    fit=linprog(np.r_[-target,target,width],A_ub=A,b_ub=np.r_[np.zeros(2*k),1],
                method='highs-ipm')
    assert fit.success
    print(plant,len(rows),int(sum((rows.crude==1)&(single<=.02000001))),
          f'{max(single):.8f}',f'{-fit.fun:.8f}')

