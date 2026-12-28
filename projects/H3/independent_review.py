"""H3 verification using only inputs/days.csv and Python's standard library."""
from collections import Counter
from datetime import date,timedelta
from itertools import combinations
import csv

sites=['USW000'+v for v in '12842 13743 13968 13994 14739 24127 24229 94846'.split()]
data={}
for row in csv.DictReader(open('inputs/days.csv')):
    day=date.fromisoformat(row['date'])
    start=date(day.year,6,1)
    j=(day-start).days
    assert j==int(row['offset'])
    assert -7<=j<99 if day.year<=2020 else 0<=j<92
    key=row['station'],day.year,j
    assert key not in data
    m,q,s=row['MQS']
    valid=m in '_H' and q=='_' and s!='_' and int(row['TMAX'])!=-9999
    assert valid==(row['status']=='ok')
    data[key]=int(row['TMAX']) if valid else None
assert len(data)==8*(40*106+5*92)

def duration(bits):
    digits=''.join(map(str,map(int,bits)))
    n=max(map(len,digits.split('0')))
    # A run of at least j ones exists iff j-fold adjacent intersections survive.
    x=int(digits,2)
    height=0
    while x:
        x&=x>>1
        height+=1
    assert n==height
    return n if n>=3 else 0

def classify(z):
    a=z[0]
    if not a or not z[-1]:return 'tie',[],False
    if a*z[-1]<0:return 'opposite',[],False
    idx=[i for i,v in enumerate(z) if a*v<0]
    return 'same',idx,any(i+1 in idx for i in idx)

assert classify([1,-1,1])[1] and not classify([1,0,1])[1]

def calc(width):
    minimal=1000
    curves={}
    for st in sites:
        for y in range(1981,1992):
            for j in range(92):
                vals=sorted(z for yr in range(y,y+30) for k in range(j-width,j+width+1)
                            if (z:=data[st,yr,k]) is not None)
                n=len(vals)
                minimal=min(minimal,n)
                assert 20*n>=19*30*(2*width+1)
                i,r=divmod(9*(n-1),10)
                curves[st,y,j]=vals[(9*n-1)//10],(10-r)*vals[i]+r*vals[i+1]
    print('minimum pool',width,minimal)
    return curves

main=calc(7)
narrow=calc(2)
baseline=set()
for rule in ['primary','type7','inclusive','narrow','level']:
    count=Counter()
    hits=set()
    maxabs=0
    for year in range(2021,2026):
        records={}
        for st in sites:
            obs=[data[st,year,j] for j in range(92)]
            if None in obs:continue
            scores=[]
            for y in range(1981,1992):
                q=[main[st,y,j][0] for j in range(92)]
                if rule=='type7':
                    bits=[10*t>main[st,y,j][1] for j,t in enumerate(obs)]
                elif rule=='inclusive':
                    bits=[t>=v for t,v in zip(obs,q)]
                elif rule=='narrow':
                    bits=[t>narrow[st,y,j][0] for j,t in enumerate(obs)]
                elif rule=='level':
                    base=[main[st,1981,j][0] for j in range(92)]
                    bits=[92*(t-v)>sum(q)-sum(base) for t,v in zip(obs,base)]
                else:
                    bits=[t>v for t,v in zip(obs,q)]
                scores.append((duration(bits),sum(bits)))
            records[st]=scores
        for a,b in combinations(records,2):
            z=[x[0]-y[0] for x,y in zip(records[a],records[b])]
            c=[x[1]-y[1] for x,y in zip(records[a],records[b])]
            kind,idx,persistent=classify(z)
            count[kind]+=1
            if idx:
                hits.add((year,a,b))
                count['hidden']+=1
                count['persistent']+=persistent
                count['constant_total_sign']+=min(c)>0 or max(c)<0
                maxabs=max(maxabs,max(abs(z[i]) for i in idx))
                if rule=='primary':
                    print(year,a,b,z,c)
    if rule=='primary':
        baseline=hits
    print(rule,dict(count),'max',maxabs,'overlap',sorted(baseline&hits))

print("Salt Lake City, 2021, all longest runs")
for y in range(1981,1992):
    st='USW00024127'
    bits=[data[st,2021,j]>main[st,y,j][0] for j in range(92)]
    n=duration(bits)
    starts=[(date(2021,6,1)+timedelta(days=i)).isoformat()
            for i in range(93-n) if n and all(bits[i:i+n])]
    print(y,n,starts)
print('June 17, 2021 TMAX and thresholds in tenths C',data[st,2021,16],
      [main[st,y,16][0] for y in range(1981,1992)])
