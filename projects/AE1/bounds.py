"""Required rates at each missing index and sharp joint rank tests."""
from bisect import bisect_right

def requirements(data,threshold):
    left=-1
    for right in range(len(data)+1):
        if right<len(data) and data[right] is None:continue
        for i in range(left+1,right):
            pos=neg=0
            for j in (left,right):
                if j<0 or j==len(data):continue
                k=abs(i-j)
                pos=max(pos,(threshold-data[j]+k-1)//k)
                neg=max(neg,(data[j]-threshold+k)//k)
            yield i,pos,neg
        left=right

class Counts:
    def __init__(self,data,threshold,period=10):
        self.known=[sum(x is not None and x>=threshold for x in data[j::period]) for j in range(period)]
        self.limits=[([],[]) for _ in range(period)]
        self.maxrate=1
        for i,p,n in requirements(data,threshold):
            plus,minus=self.limits[i%period]
            plus.append(p)
            minus.append(n)
            self.maxrate=max(self.maxrate,p,n)
        for p,n in self.limits:
            p.sort()
            n.sort()

    def intervals(self,R=None):
        if R is None:R=self.maxrate
        return [(k+len(n)-bisect_right(n,R),k+bisect_right(p,R)) for k,(p,n) in zip(self.known,self.limits)]

def compare(A,B):
    diff=[(l-v,u-w) for (l,u),(w,v) in zip(A,B)]
    low=sum(l for l,u in diff)
    high=sum(u for l,u in diff)
    for j,(l,u) in enumerate(diff):
        pos=int(u>=1 and low-l+max(1,l)<0)
        neg=int(l<=-1 and high-u+min(-1,u)>0)
        forced=int(l>0 and high<0)-int(u<0 and low>0)
        yield dict(minute=6*j,hour_min=l,hour_max=u,ref_min=low,ref_max=high,
                   pos_possible=pos,neg_possible=neg,forced=forced)
