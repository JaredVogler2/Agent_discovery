"""Separate base-mask sweep using raw SHP vertices and even-odd intersections."""
import csv,hashlib,io,struct,urllib.request,zipfile
from collections import Counter
import numpy as np

def expand(begin,end):
    n=end-begin
    idx=np.repeat(np.arange(len(n)),n)
    return idx,begin[idx]+np.arange(len(idx))-(n.cumsum()-n)[idx]

def raster(year,prefix):
    row=next(s.split() for s in open(prefix+'-source.txt') if s.startswith(str(year)+' https'))
    data=urllib.request.urlopen(row[1],timeout=90).read()
    assert hashlib.sha256(data).hexdigest()==row[2]
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        buf=z.read('SGI_'+str(year)+('_glaciers' if year==2016 else '')+'.shp')
    pos=100
    cells=[]
    ids=[]
    ties=0
    records=list(csv.DictReader(open(f'{prefix}-{year}.csv')))
    for rid,r in enumerate(records,1):
        rec,size=struct.unpack_from('>ii',buf,pos)
        pos+=8
        typ=struct.unpack_from('<i',buf,pos)[0]
        assert rec==rid and typ in (5,15,25)
        m,n=struct.unpack_from('<ii',buf,pos+36)
        starts=np.frombuffer(buf,'<i4',m,pos+44)
        xy=np.frombuffer(buf,'<f8',2*n,pos+44+m*4).reshape(-1,2)
        pos+=size*2
        ends=np.r_[starts[1:],n]-1
        assert np.array_equal(xy[starts],xy[ends])
        ok=np.ones(n,dtype=bool)
        ok[ends]=False
        x,y=xy[ok].T
        X,Y=xy[np.flatnonzero(ok)+1].T
        def ceil(a):return np.ceil((a-10)/20).astype('int64')
        def floor(a):return np.floor((a-10)/20).astype('int64')
        j,k=expand(ceil(np.minimum(y,Y)),ceil(np.maximum(y,Y)))
        u=x[j]+(20*k+10-y[j])*(X[j]-x[j])/(Y[j]-y[j])
        order=np.lexsort((u,k))
        left,right=order[::2],order[1::2]
        assert np.array_equal(k[left],k[right])
        z,col=expand(ceil(u[left]),floor(u[right])+1)
        hit=k[left[z]]*1000000+col
        # Include vertices and horizontal edges omitted at upper endpoints.
        at=(20*ceil(y)+10==y)
        h=at&(y==Y)
        j,t=expand(ceil(np.minimum(x[h],X[h])),floor(np.maximum(x[h],X[h]))+1)
        v=at&(20*ceil(x)+10==x)
        hit=np.unique(np.r_[hit,ceil(y[h])[j]*1000000+t,ceil(y[v])*1000000+ceil(x[v])])
        ties+=int(len(hit)!=int(r['base']))
        cells.append(hit)
        ids.append(np.full(len(hit),int(r['id']),dtype=np.int32))
    assert pos==len(buf)
    print(year,'records',len(records),'mask',sum(map(len,cells)),'different counts',ties,flush=True)
    return np.concatenate(cells),np.concatenate(ids)

a,l=raster(1973,'dev')
for year,prefix in [(2010,'dev'),(2016,'transfer')]:
    b,r=raster(year,prefix)
    common,i,j=np.intersect1d(a,b,return_indices=True)
    pairs,count=np.unique(l[i].astype(np.int64)*1000000+r[j],return_counts=True)
    ref=Counter({int(v['a'])*1000000+int(v['b']):int(v['n']) for v in csv.DictReader(open(prefix+'-base-0.csv'))})
    got=Counter(dict(zip(pairs,count)))
    print(prefix,'shared',len(i),'extra',sum((got-ref).values()),'missing',sum((ref-got).values()))
    a,l=b,r

