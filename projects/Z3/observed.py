"""Rebuild complete interior-day truth directly from the extracted samples."""
import pandas as pd
import numpy as np
d=pd.read_csv('levels.csv.gz')
d['day']=d.stamp//10000
d['minute']=d.stamp%10000
assert not d.duplicated(['site','stamp']).any()
w=d.pivot(index=['site','day'],columns='minute',values='Leq100')
assert len(w.dropna())==0
labels=[(m//60)*100+m%60 for m in range(5,1435,5)]
X=w[labels].dropna()
X=X[((X>=2000)&(X<=13000)).all(axis=1)]
E=10**(X.to_numpy()/1000)
Y=E/E.mean(axis=1,keepdims=True)
hot=Y>10**.3
s=(Y*hot).mean(axis=1)
b=((Y-1)*hot).mean(axis=1)
q=pd.read_csv('daily.csv.gz').rename(columns={'stamp':'day'})
for name,subset in q.groupby('mode'):
    m=subset.set_index(['site','day']).sort_index()
    assert m.index.equals(X.index)
    assert np.all((m['inf']-1e-8<=s)&(s<=m.sup+1e-8)&(m.c1-1e-8<=b))
    assert not ((m.c1>.5000001)&(b<=.5)).any()
    print(name,len(s),int(sum(s>.5)),int(sum(b>.5)),int(sum(m.c1>.5000001)))
