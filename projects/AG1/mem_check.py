"""Post-result quadrature QA via Fourier series of the positive cosine."""
import numpy as np
import pandas as pd

data=pd.read_csv('bands.csv').merge(pd.read_csv('panel.csv'),on=['idx','bin'])
rot=np.exp(-1j*np.deg2rad(data.normal.to_numpy()))
scale=np.where(data.scenario=='mixed',.99,1.)
c1=scale*rot*(data.waveA1Value.to_numpy()+1j*data.waveB1Value.to_numpy())
c2=scale*rot**2*(data.waveA2Value.to_numpy()+1j*data.waveB2Value.to_numpy())
p=(c1-c2*np.conj(c1))/(1-abs(c1)**2)
r=c2-p*c1
g=np.sqrt(p*p+4*r)
l,k=(p+g)/2,(p-g)/2
roots=np.r_[l,k]
assert max(abs(roots))<1 and min(abs(g))>1e-6 and min(abs(roots))>1e-6
a=(c1-k)/g
def kernel(z):
    return ((z+1/z)*np.arctan(z)-1)/2
answer=1/np.pi+c1.real/2+2/np.pi*(a*kernel(l)+(1-a)*kernel(k)).real
err=abs(answer-data.mem.to_numpy())
print('rows',len(err),'max modulus',max(abs(roots)),'minimum separation',min(abs(g)))
print('maximum absolute discrepancies',max(err))
print('largest excursion outside envelope',max(0,max(answer-data.hi),max(data.lo-answer)))
data['series']=answer*data.weight
data['grid']=data.mem*data.weight
agg=data.groupby(['scenario','idx','normal'])[['grid','series']].sum()
print('max aggregate discrepancy',abs(agg.series-agg.grid).max())
agg.to_csv('mem_check.csv')
