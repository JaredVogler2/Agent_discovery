from independent import maximum,mode,resultant
import csv,gzip,math,cmath
from collections import defaultdict,Counter
panel=defaultdict(list)
with gzip.open('2024/inputs/raw.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        panel[r['site'],r['stamp'][:10]].append((int(r['degree']),int(r['speed'])))
out=Counter()
def index(x):
    t=4*(x+1)
    return min(7,max(0,math.floor(round(t) if abs(t-round(t))<=1e-12 else t)))
for a in panel.values():
    b=[z for z in a if z[1]>30]
    slow=[z for z in a if z[1]<=30]
    n=len(slow)
    if len(a)<16 or len(b)<6 or not n:continue
    u,v=resultant(a),resultant(b)
    if min(abs(u),abs(v))<1e-8:continue
    m,_=mode(a)
    w,c=mode(b)
    out['days']+=1
    out['mode changes']+=int(w!=m)
    threshold=abs(v)/math.sqrt(2)
    D=n*30
    if D<=threshold+1e-7:continue
    out['possible']+=1
    tests={}
    angles=[cmath.phase(v)+sign*3*math.pi/4 for sign in (-1,1)]
    tests['full']=max(maximum(n,m,c,t) for t in angles)
    tests['low']=max(maximum(n,mode(slow)[0],Counter(),t) for t in angles)
    h=u-v
    relative=h*v.conjugate()/abs(v)/D
    tests['size']=min(8,1+int(abs(h)*8/D+1e-12))*D/8

    octant=0 if abs(h)<1e-8 else math.floor(math.degrees(cmath.phase(h))/45+.5+1e-12)%8
    tests['octant']=max(1e-8,D*max(math.cos(max(0,abs(math.remainder(t-octant*math.pi/4,2*math.pi))-math.pi/8)) for t in angles))
    for key,value in [('axial',relative.real),('transverse',relative.imag)]:
        l=index(value)/4-1
        r=l+.25
        candidates=[l,r]+[s/math.sqrt(2) for s in (-1,1) if l<=s/math.sqrt(2)<=r]
        tests[key]=D/math.sqrt(2)*max(math.sqrt(max(0,1-x*x))+(abs(x) if key=='transverse' else -x) for x in candidates)
    for k,value in tests.items():
        actual=max((h*cmath.exp(-1j*t)).real for t in angles)
        assert actual<=value+1e-7,(k,actual,value)
        out[k]+=int(value<threshold-1e-7)
print(sorted(out.items()))
