"""Compare fixed-angle outputs with scalar logistic arithmetic from source."""
import math,csv,sys
from analyze import read,score,hidden,resp,np


def scalar(x):
    def normal(v,r):
        return 2*(v-r[0])/(r[1]-r[0])-1
    bounds=resp['bounds']
    a=list(x)+[math.cos(math.radians(i)) for i in (5,35)]
    u=[normal(v,r) for v,r in zip(a,bounds)]+[math.cos(math.radians(90))]
    mids=[]
    for row in resp['weights'][:5]:
        t=row[0]
        for w,v in zip(row[1:],u):
            t+=w*v
        mids.append(2/(1+math.exp(-2*t))-1)
    layer=resp['weights'][-1]
    t=layer[0]
    for w,v in zip(layer[1:],mids):
        t+=w*v
    return (t+1)*(bounds[-1][1]-bounds[-1][0])*.5+bounds[-1][0]


if __name__=='__main__':
    site=sys.argv[1]
    x,_,_,clean,_,_=read(site)
    ok=clean.all(0)
    for d in (0,1):
        s=x[d,ok][::997]
        err=max(abs(score(hidden(s,35))-np.array([scalar(v) for v in s])))
        assert err<1e-12
        y=score(hidden(x[d,ok],35))
        print(site,d,len(s),err,int((y<0).sum()),int((y>1).sum()))
