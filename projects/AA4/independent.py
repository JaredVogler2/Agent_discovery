"""Pair two triples of rows. Use vectorized integer signatures and angular roots."""
from collections import defaultdict
from itertools import product
import numpy as np

rows=[v for v in product((0,1),repeat=6) if sum(v)==3]
classes=defaultdict(list)
for triple in product(rows,repeat=3):
    classes[tuple(map(sum,zip(*triple)))].append(triple)
def assemble():
    for group in classes.values():
        s=np.asarray(group,dtype=np.int8)
        yield np.concatenate([np.repeat(s,len(s),axis=0),np.tile(1-s,(len(s),1,1))],axis=1)
M=np.concatenate(list(assemble()))
print('balanced matrices',len(M))
codes=M.reshape(-1,36)@(1<<np.arange(35,-1,-1))
def widths(k):return np.array([1+int(j==0 or j==k) for j in range(6)])
def family(own,cross,D):
    category=cross+np.roll(cross,-1)-2
    signatures=[]
    angles=np.full(len(M),np.arccos(.125*(2+max(category))))
    for q in range(3):
        sums=D[:,:,category==q].sum(axis=2)
        signatures.append(sums@own)
        for w in (1,2):
            # solve .92 cos g - .25 w sin g = .125 (2+q)
            limit=np.arccos(.125*(2+q)/np.hypot(.92,.25*w))-np.arctan2(.25*w,.92)
            mask=sums[:,own==w].any(axis=1)
            angles[mask]=np.minimum(angles[mask],limit)
    return np.stack(signatures,axis=1),angles
D=M!=np.roll(M,-1,axis=2)
E=M.transpose(0,2,1)
E=E!=np.roll(E,-1,axis=2)
best=-1

for a,b in product(range(1,4),repeat=2):
    x,y=widths(a),widths(b)
    s1,g1=family(x,y,D)
    s2,g2=family(y,x,E)
    S=np.column_stack((s1,s2))
    h=S@(50**np.arange(5,-1,-1))
    g=np.rad2deg(np.minimum(g1,g2))
    unique,index=np.unique(h,return_inverse=True)
    low=np.full(len(unique),90.)
    high=np.zeros(len(unique))
    np.minimum.at(low,index,g)
    np.maximum.at(high,index,g)
    delta=high-low
    print(a,b,len(unique),sum(delta>1e-9),round(max(delta),9))
    if max(delta)>best+1e-9:
        best=max(delta)
        i=np.argmax(delta>best-1e-9)
        group=index==i
        winner=(a,b,S[group][0].tolist(),*[format(min(codes[group&(abs(g-t)<1e-9)]),'036b') for t in (low[i],high[i])])
print('winner',*winner)
