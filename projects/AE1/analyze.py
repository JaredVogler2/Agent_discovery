"""Apply frozen station caps and compare paired hourly and full-grid ranks."""
import csv,itertools
from panel import read,save,coverage
from bounds import Counts,compare

def loss(A,B,a,b,j):
    lo=0
    hi=max(A.maxrate,B.maxrate)
    def forced(k):return list(compare(A.intervals(a+k),B.intervals(b+k)))[j]['forced']
    assert forced(lo) and not forced(hi)
    while hi-lo>1:
        mid=(lo+hi)//2
        if forced(mid):lo=mid
        else:hi=mid
    return hi

def main():
    with open('calibration_caps.csv') as src:
        cal={r['station']:r for r in csv.DictReader(src)}
    cov=[]
    limits={}
    model={}
    for s,y,levels in read('test',[2024,2025]):
        r=int(cal[s]['cap'])
        c=coverage(levels,r)
        fit=int(c['minimum_cap']<=r and int(cal[s]['coverage_ok']) and c['coverage_ok'])
        limits[y,s]=dict(main=r,double=2*r,free=None,strict=r,lower=r,upper=r,minimum=max(1,c['minimum_cap']))
        if fit:
            main=Counts(levels,0)
            model[y,s]=dict(main=main,double=main,free=main,strict=Counts(levels,1),
                            lower=Counts(levels,-50),upper=Counts(levels,50),minimum=main)
        def unresolved(R):
            return sum(u-l for l,u in main.intervals(R)) if fit else ''
        cov.append(dict(station=s,year=y,cap=r,**c,eligible=fit,
                        unknown=unresolved(r),unknown_twice=unresolved(2*r)))
    save('coverage',cov)
    rows=[]
    eligible=[]
    for y in (2024,2025):
        n=0
        for s,t in itertools.combinations(cal,2):
            if (y,s) not in model or (y,t) not in model:continue
            n+=1
            pair={}
            for mode in limits[y,s]:
                A,B=model[y,s][mode],model[y,t][mode]
                a,b=limits[y,s][mode],limits[y,t][mode]
                pair[mode]=list(compare(A.intervals(a),B.intervals(b)))
                for j,d in enumerate(pair[mode]):
                    k=''
                    if mode=='main' and d['forced']:
                        if not list(compare(A.intervals(),B.intervals()))[j]['forced']:k=loss(A,B,a,b,j)
                    rows.append(dict(year=y,first=s,second=t,model=mode,**d,loss_increment=k))
            for j in range(10):
                chain=[pair[m][j] for m in ('minimum','main','double','free')]
                for v,w in zip(chain,chain[1:]):
                    assert not w['forced'] or w['forced']==v['forced']
                    assert all(v[k]<=w[k] for k in ['pos_possible','neg_possible'])
        eligible.append(n)
    print('eligible',eligible,'gate',min(eligible)>=6 and sum(eligible)>=18)
    if not rows:return
    save('results',rows)
    for mode in limits[y,s]:
        sub=[r for r in rows if r['model']==mode]
        print(mode,len(sub),'possible',sum(bool(r['pos_possible'] or r['neg_possible']) for r in sub),
              'forced',sum(bool(r['forced']) for r in sub),'forced at :00',sum(bool(r['forced']) and r['minute']==0 for r in sub))
    for r in rows:
        if r['loss_increment']!='':print('new',r)
if __name__=='__main__':main()
