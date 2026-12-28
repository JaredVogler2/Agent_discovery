"""H3 calendar-normal diagnostic using exact rational threshold calculations."""
import csv
from datetime import date,timedelta
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from retrieve import SITES,SECOND

HERE = Path(__file__).resolve().parent
WINDOWS = range(1981,1992)
TARGETS = range(2021,2026)
METHODS = ['primary','level','type7','inclusive','narrow']


def load(panel,sites):
    data = {}
    with (HERE/panel/'days.csv').open() as f:
        for row in csv.DictReader(f):
            d = date.fromisoformat(row['date'])
            off = int(row['offset'])
            assert d==date(d.year,6,1)+timedelta(days=off)
            key = row['station'], d.year, off
            assert key not in data
            data[key] = int(row['TMAX']) if row['status']=='ok' else None
    assert len(data)==len(sites)*(106*40+92*5)
    return data


def thresholds(data,st,width):
    rows = []
    nearest,interp = {},{}
    for start in WINDOWS:
        nearest[start],interp[start] = [],[]
        for d in range(92):
            nums = [data[st,y,t] for y in range(start,start+30)
                    for t in range(d-width,d+width+1)]
            nums = sorted(x for x in nums if x is not None)
            n = len(nums)
            assert n
            nr = nums[(9*n-1)//10]
            i,r = divmod(9*(n-1),10)
            t7 = Q((10-r)*nums[i]+r*nums[min(i+1,n-1)],10)
            nearest[start].append(nr)
            interp[start].append(t7)
            rows.append([st,width,start,d,n,nr,t7])
    valid = all(row[4]*100>=95*(2*width+1)*30 for row in rows)
    return valid,rows,nearest,interp


def duration(bits):
    maximum = max(map(len,bits.split('0')))
    zeros = [-1]+[i for i,t in enumerate(bits) if t=='0']+[len(bits)]
    assert maximum==max(b-a-1 for a,b in zip(zeros,zeros[1:]))
    return maximum if maximum>=3 else 0


def classify(diff):
    if not diff[0] or not diff[-1]:
        return 'tie',False,0
    if diff[0]*diff[-1]<0:
        return 'disagree',False,0
    opposite = [abs(v) if v*diff[0]<0 else 0 for v in diff]
    persistent = any(a*b>0 for a,b in zip(opposite,opposite[1:]))
    return ('hidden' if max(opposite) else 'agree'),persistent,max(opposite)


def report(panel, sites, prefix):
    assert classify([1,-1,1])==('hidden',False,1)
    assert classify([1,0,1])==('agree',False,0)
    assert classify([-1,3,2,-1])==('hidden',True,3)
    print(panel)
    data = load(panel,sites)
    quantiles = [['station','half_width','start','offset','valid_days','nearest','type7']]
    masks = [['station','target','method','start','exceedances','duration','mask']]
    paired = [['A','B','target','method','duration_diff','count_diff','endpoint_test',
               'persistent','max_opposite_margin','count_constant_sign']]
    scores = {}
    for st in sites:
        valid,rows,nr,t7 = thresholds(data,st,7)
        narrow_valid,nrows,narrow,_ = thresholds(data,st,2)
        quantiles += rows+nrows
        if not valid:
            continue
        level = {}
        for w in WINDOWS:
            shift = Q(sum(nr[w])-sum(nr[1981]),92)
            level[w] = [v+shift for v in nr[1981]]
            assert sum(level[w])==sum(nr[w])
        curves = dict(primary=nr,level=level,type7=t7,inclusive=nr,narrow=narrow)
        for y in TARGETS:
            summer = [data[st,y,d] for d in range(92)]
            if None in summer:
                continue
            for label,curve in curves.items():
                if label=='narrow' and not narrow_valid:
                    continue
                scored = []
                for start in WINDOWS:
                    flags = [t>=q if label=='inclusive' else t>q for t,q in zip(summer,curve[start])]
                    bits = ''.join('1' if b else '0' for b in flags)
                    length = duration(bits)
                    scored.append((length,sum(flags)))
                    masks.append([st,y,label,start,sum(flags),length,bits])
                scores[st,y,label] = scored
    primary = set()
    for label in METHODS:
        group = []
        hidden = set()
        for a,b in combinations(sites,2):
            for y in TARGETS:
                if (a,y,label) not in scores or (b,y,label) not in scores:
                    continue
                d = [i-k for (i,j),(k,l) in zip(scores[a,y,label],scores[b,y,label])]
                c = [j-l for (i,j),(k,l) in zip(scores[a,y,label],scores[b,y,label])]
                name,persistent,margin = classify(d)
                if name=='hidden':
                    hidden.add((a,b,y))
                group.append([a,b,y,label,' '.join(map(str,d)),' '.join(map(str,c)),name,
                              int(persistent),margin,int(min(c)>0 or max(c)<0)])
        if label=='primary':
            primary = hidden
            common = set.intersection(*({(a,y),(b,y)} for a,b,y in hidden)) if hidden else set()
            print('Distinct hidden years',sorted({y for a,b,y in hidden}), 'shared', sorted(common))
        print(label, 'pairs', len(group), 'endpoint tie, disagreement, same sign',
              *(sum(row[6] in keys for row in group)
                for keys in [('tie',),('disagree',),('hidden','agree')]),
              'hidden, persistent, stable count order, max margin, overlap',
              len(hidden),sum(row[7] for row in group),
              sum(row[9] for row in group if row[6]=='hidden'),
              max((row[8] for row in group),default=0),len(hidden & primary))
        paired.extend(group)
    for name,rows in [('quantiles',quantiles),('masks',masks),('pairs',paired)]:
        with (HERE/(prefix+name+'.csv')).open('w',newline='') as f:
            csv.writer(f,lineterminator='\n').writerows(rows)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    report('inputs',SITES,'')
    report('replication',SECOND,'replication_')
