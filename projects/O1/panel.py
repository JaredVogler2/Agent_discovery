"""Paired agency report filters, with every SID assigned one status and longest run."""
from datetime import datetime,timedelta
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import groupby
from operator import itemgetter
import csv,gzip,sys
from solver import S

CASES=('main','tokyo','jtwc','wide20','wide40')
PERIODS={'development':range(2016,2020),'reserved':range(2020,2024)}
H=timedelta(hours=6)

def write(path,keys,rows):
    with open(path+'.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([keys.split(),*rows])

def box(l,r,case):
    d={'wide20':20,'wide40':40}.get(case,5)*S//100
    if case=='tokyo':r=l
    if case=='jtwc':l=r
    return min(l,r)-d,max(l,r)+d

def select(label):
    source=defaultdict(list)
    with gzip.open('raw.csv.gz','rt') as f:
        for row in csv.DictReader(f):
            if int(row['SEASON']) in PERIODS[label]:
                source[row['SID']].append(row)
    kept={}
    audit=[]
    panel=[]
    keys='basin type timing duplicate agency flag grade latitude'
    def scaled(x):
        v=F(x)*S
        assert v.denominator==1 and abs(v)<=90*S
        return int(v)
    for sid,rows in sorted(source.items()):
        reason=Counter()
        times=Counter(r['ISO_TIME'] for r in rows)
        reports=[]
        for r in rows:
            t=datetime.fromisoformat(r['ISO_TIME'])
            if r['BASIN']!='WP':reason['basin']+=1
            elif r['TRACK_TYPE'].upper()!='MAIN':reason['type']+=1
            elif t.hour%6 or t.minute or t.second:reason['timing']+=1
            elif times[r['ISO_TIME']]!=1:reason['duplicate']+=1
            elif r['USA_AGENCY'].upper()!='JTWC_WP':reason['agency']+=1
            elif len(r['IFLAG'])<2 or not set(r['IFLAG'][:2])<=set('OIV'):reason['flag']+=1
            elif r['TOKYO_GRADE'] not in ['3','4','5']:reason['grade']+=1
            elif not r['TOKYO_LAT'] or not r['USA_LAT']:reason['latitude']+=1
            else:
                x,y=map(scaled,[r['TOKYO_LAT'],r['USA_LAT']])
                reports.append((t,x,y,r))
        assert len(reports)+sum(reason.values())==len(rows)
        reports.sort()
        runs=[list(g) for _,g in groupby(enumerate(reports),lambda kv:kv[1][0]-kv[0]*H)]
        best=[q for i,q in max(runs,key=len,default=[])]
        agree=sum(abs(x-y)<=S//10 for t,x,y,r in best)
        off=sum(z%(S//10)!=0 for t,x,y,r in reports for z in [x,y])
        assert len({r['SEASON'] for r in rows})==1
        audit.append([sid,rows[0]['SEASON'],len(rows),*[reason[k] for k in keys.split()],
                      len(reports),off,len(runs),len(best),best[0][0] if best else '',agree,int(len(best)>=9)])
        if len(best)<9:continue
        kept[sid]={k:[box(x,y,k) for t,x,y,r in best] for k in CASES}
        for i,(t,x,y,r) in enumerate(best):
            panel.append([sid,r['SEASON'],r['NAME'],i,t,r['TOKYO_LAT'],r['USA_LAT'],int(abs(x-y)<=S//10)])
    write(label+'_audit','sid season rows '+keys+' accepted offgrid runs length start overlaps eligible',audit)
    write(label+'_panel','sid season name index time tokyo jtwc overlap',panel)
    print('block SIDs eligible points overlap fully_overlapping',label,len(source),len(kept),len(panel),
          sum(r[-1] for r in panel),sum(r[-1] and r[-2]==r[-4] for r in audit),flush=True)
    print('exclusions',dict(zip(keys.split(),map(sum,zip(*(r[3:11] for r in audit))))),
          'offgrid',sum(r[12] for r in audit),flush=True)
    return kept

if __name__=='__main__':select(sys.argv[1])
