"""Independent check with fixed Fourier projections and residualized time."""
import csv,gzip
from collections import defaultdict
from datetime import datetime,timedelta
from math import pi,sqrt,log,cos,sin,exp
from cmath import phase
from statistics import mean,median
from pathlib import Path

W=pi/12
D=sqrt(2)
N=168
t=list(range(N))
waves=[[fun(h*W*x) for x in t] for h in [1,2] for fun in [cos,sin]]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

T=[x-83.5 for x in t]
resid=[z-sum(v[i]*dot(v,T)/84 for v in waves) for i,z in enumerate(T)]
def coefs(y):
    slope=dot(resid,y)/dot(resid,resid)
    adjusted=[p-slope*s for p,s in zip(y,T)]
    a,b,c,d=[dot(v,adjusted)/84 for v in waves]
    return complex(a,-b),complex(c,-d)

def feat(x,y):
    return [log(abs(p)/abs(q)) for p,q in zip(x,y)]+[phase(p*q.conjugate()) for p,q in zip(x,y)]

def methods(row,ref):
    a,b,p,q=[x-y for x,y in zip(row,ref)]
    p=(p+pi)%(2*pi)-pi
    q=(q+pi)%(2*pi)-pi
    # remove the projection of the clock regressor on the diffusion column
    r=(1+2*D)/6
    j=[-r,-D*r,1-r,2-D*r]
    return (dot(j,[a,b,p,q])/dot(j,j)/W,(p+2*q)/5/W,p/W,(p-a)/W,(q-D*p)/(2-D)/W)


def ideal(delta,s):
    y=[sum(exp(-(0.5+delta)*sqrt(h))*cos(h*W*(x-s)-(0.5+delta)*sqrt(h))
           for h in [1,2]) for x in t]
    return feat([1,1],coefs(y))


def records():
    by=defaultdict(dict)
    with gzip.open(Path(__file__).with_name('inputs.csv.gz'),'rt') as f:
        for r in csv.DictReader(f):
            hour=datetime.strptime(r['LST_DATE']+r['LST_TIME'],'%Y%m%d%H%M')-timedelta(hours=1)
            assert hour.strftime('%Y-%m-%dT%H')==r['local_hour_start']
            idx=int((hour-datetime(hour.year,5,1)).total_seconds()//3600)
            block=by[r['site'],hour.year]
            assert idx not in block
            block[idx]=[float(r[k]) for k in ['P_CALC','SOIL_MOISTURE_5','SOIL_TEMP_5','SOIL_TEMP_10','SOIL_TEMP_20']]
    return by


def profiles(by,depth):
    for (site,y),annual in by.items():
        for week in range(21):
            start=week*N
            def vals(col,low,high):
                return [annual[start+i][col] for i in range(low,high)]
            try:
                rain=vals(0,0,N)
                moisture=vals(1,-24,N)
                x=vals(depth,-1,N+1)
                z=vals(depth+1,-1,N+1)
            except KeyError:
                continue
            if not (min(rain)>=0 and max(rain)<=500 and min(moisture)>=0 and max(moisture)<=1
                    and min(x+z)>=-40 and max(x+z)<=70):
                continue
            total=round(sum(rain),8)
            sums=[sum(moisture[i:i+24]) for i in range(0,192,24)]
            change=round((max(sums[1:])-sums[0])/24,10)
            if total<=1:
                label='dry'
            elif total>=12:
                label='wet' if change>=.025 else 'other'
            else:
                continue
            upper=coefs(x[1:-1])
            lower=[coefs(z[i:i+N]) for i in (2,1,0)]
            if min(abs(upper[0]),abs(lower[1][0]))<.2:
                continue
            yield site,y,label,min(abs(upper[1]),abs(lower[1][1])),[feat(upper,v) for v in lower]


def summaries(rows,floor,label):
    ref=defaultdict(list)
    hold=defaultdict(list)
    for station,y,tag,amp,features in rows:
        if amp<floor:
            continue
        if y<=2022 and tag=='dry':
            ref[station].append(features[1])
        if y>=2023 and tag==label:
            hold[station].append(features)
    def classify(u):
        return int(u>.5)-int(u<-.5)
    for st in sorted(hold):
        if min(len(ref[st]),len(hold[st]))<4:
            continue
        baseline=list(map(median,zip(*ref[st])))
        vals=[[methods(x,baseline) for x in week] for week in hold[st]]
        scores=[]
        for j in range(5):
            seq=[(trip[s+1][j],s,trip[1][j]) for trip in vals for s in (-1,0,1)]
            scores.append((mean(abs(u-s) for u,s,z in seq),
                           mean(classify(u)==s for u,s,z in seq),
                           mean(classify(u)!=0 for u,s,z in seq if not s),
                           mean(abs(u-z-s) for u,s,z in seq if s)))
        yield st,len(vals),scores


if __name__=='__main__':
    err=max(abs(methods(ideal(d,s),ideal(0,0))[0]-s)
            for d in (-.2,0,.2) for s in (-1,0,1))
    print('ideal error',err)
    assert err<1e-9
    by=records()
    for depth in (2,3):
        rows=list(profiles(by,depth))
        for floor in (.05,.10):
            for label in ['wet','dry','other']:
                sites=list(summaries(rows,floor,label))
                print(depth,floor,label,len(sites),sum(s[1] for s in sites))
                if not sites:continue
                for j in range(5 if (depth,floor,label)==(2,.05,'wet') else 2):
                    print(j,*[round(mean(v),7) for v in zip(*(s[2][j] for s in sites))])
                if (depth,floor,label)==(2,.05,'wet'):
                    for st,n,scores in sites:
                        print(st,n,scores[0][:2],scores[1][:2])
                    difference=[v[0][0]-v[1][0] for st,n,v in sites]
                    print('leave one out',[mean(difference[:i]+difference[i+1:]) for i in range(len(sites))])
