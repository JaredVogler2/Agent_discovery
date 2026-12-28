"""Registered archive panel and derived daily validation cases."""
from collections import Counter,defaultdict
import math,csv,io,gzip,itertools,subprocess,sys

exe=sys.argv[1] if len(sys.argv)>1 else '/tmp/z3-solve'
def save(path,rows):
    with open(path+'.csv','w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def panels():
    sample=[]
    daily=[]
    skip=Counter()
    closest=[10.,10.]
    complete=Counter()
    with gzip.open('levels.csv.gz','rt') as f:
        rows=csv.reader(f)
        next(rows)
        for (site,date),g in itertools.groupby(rows,key=lambda r:(r[0],r[1][:8])):
            data=[]
            for _,stamp,*cols in g:
                values=list(map(int,cols))
                if stamp[-4:] in ('0005','0605','1205','1805'):
                    sample.append(dict(site=site,stamp=stamp,eq=values[0],p10=values[1],p95=values[2]))
                if stamp[-4:] not in ('0000','2355'):data.append(values[0])
                complete[site,date]+=1
            if len(data)!=286:
                skip['incomplete']+=1
                continue
            if min(data)<2000 or max(data)>13000:
                skip['outside']+=1
                continue
            data.sort(reverse=True)
            norm=math.fsum(10**(x/1000) for x in data)
            mean=1000*math.log10(norm/286)
            high=[x for x in data if x>mean+300]
            closest[0]=min(closest[0],min(abs(x-mean-300) for x in data))
            closest[1]=min(closest[1],min(abs((mean%step)-step/2) for step in (10,100)))
            share=math.fsum(10**(x/1000) for x in high)/norm
            daily.append(dict(site=site,stamp=date,eq=mean,**{'p'+str(p):data[rank(286,p)-1] for p in (1,10,50,95)},
                              m=len(high),share=share,capped=share-len(high)/286))
    print('complete 288-label days',sum(n==288 for n in complete.values()),len(complete))
    assert len(daily)>=100
    print('sampled',len(sample),'daily eligible',len(daily),'day exclusions',skip,'min tie distances cdb',closest)
    assert min(closest)>1e-9
    save('sample',sample)
    if daily:save('days',daily)
    return sample,daily

def rank(n,p,alt=False):
    return n*p//100+1 if alt else (n*p+99)//100

def specification(r,mode):
    daily=len(r['stamp'])==8
    n=286 if daily else (3000 if mode=='fine' else 300)
    lo,hi=(0,160000) if mode=='wide' else (20000,130000)
    step=100 if mode=='whole' else (10 if daily else 1)
    val=lambda x:math.floor(x/step+.5)*step*10 if isinstance(x,float) else ((2*x+step)//(2*step))*step*10
    pct=[1,10,50,95] if mode=='extra' else ([10] if mode=='one' else [10,95])
    plan=[n,val(r['eq']),step*5,lo,hi,len(pct)]
    for p in pct:plan.extend([rank(n,p,mode=='next'),val(r['p'+str(p)])])
    return plan

columns='first last number inf sup c05 c1 c15 m1 z1'.split()
def run(cases):
    lines=[' '.join(map(str,case)) for case in cases]
    out=subprocess.check_output([exe],input='\n'.join(lines)+'\n',text=True)
    raw=out.splitlines()
    assert len(raw)==len(lines)
    return [[int(z) if j in (0,1,2,8) else float(z) for j,z in enumerate(t.split())] for t in raw]

def analyze(panel,name,modes):
    groups=defaultdict(Counter)
    dates=defaultdict(set)
    robust=defaultdict(set)
    with gzip.GzipFile(name+'.csv.gz','wb',mtime=0) as stream,io.TextIOWrapper(stream,encoding='utf8') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['site','stamp','mode']+columns)
        for start in range(0,len(panel),1000):
            batch=panel[start:start+1000]
            ans=iter(run(specification(r,m) for r in batch for m in modes))
            for r in batch:
                strict=True
                for mode in modes:
                    w=next(ans)
                    site=r['site']
                    st=r['stamp']
                    bad=w[0]<0
                    out.writerow([site,st,mode]+(['']*len(w) if bad else w))
                    key=(site,mode)
                    g=groups[key]
                    g['n']+=1
                    if bad:
                        g['bad']+=1
                        strict=False
                        assert name!='daily'
                        continue
                    a,b,c05,c1,c15=w[3:8]
                    assert -1e-8<c15<=c1+1e-8<=c05+2e-8<=a+3e-8<=b+4e-8<=1+5e-8
                    if name=='daily':
                        assert a-1e-8<=r['share']<=b+1e-8 and c1<=r['capped']+1e-8
                        g['truth']+=int(r['share']>.5000001)
                        g['truth_cap']+=int(r['capped']>.5000001)
                    for col,val in zip(('high','cap05','cap1','cap15'),(a,c05,c1,c15)):
                        g[col]+=int(val>.5000001)
                    if c1>.5000001:dates[key].add(st[:8])
                    else:strict=False
                    g['ruled_out']+=int(b<.4999999)
                    g['width']+=b-a
                if strict:robust[site].add(st[:8])
    rows=[]
    for (s,m),g in sorted(groups.items()):
        rows.append(dict(site=s,mode=m,**{k:g[k] for k in 'n bad high cap05 cap1 cap15 ruled_out truth truth_cap'.split()},
                         dates=len(dates[s,m]),joint_dates=len(robust[s]) if m=='main' else '',mean_width=g['width']/max(1,g['n']-g['bad'])))
    save(name+'_counts',rows)
    for mode in modes:
        items=[x for x in rows if x['mode']==mode]
        print(name,mode,*[(key,sum(r[key] for r in items)) for key in ('n','bad','high','cap05','cap1','cap15','ruled_out','truth','truth_cap')])
        if name=='within':print('sites>=500',sum(r['n']-r['bad']>=500 for r in items),'sites>=5 dates',sum(r['dates']>=5 for r in items))
    print('sites retaining 5 dates across models',sum(len(v)>=5 for v in robust.values()))

if __name__=='__main__':
    sample,daily=panels()
    analyze(sample,'within',['main','next','fine','wide','one'])
    if daily:analyze(daily,'daily',['main','whole','extra'])
