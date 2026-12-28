"""Run registered synthetic controls and field panel. No random draws."""
from decision import *
import csv,gzip,io

fields='station date gap_m setting full_ref line ref_cap line_cap status fixed first_min first_max second_min second_max'.split()

def synthetic():
    for lapse in (2,3,6):
        t=[-lapse*25*j for j in range(65)]
        assert detect(t)==((0,None,None) if lapse==2 else (None,None,None))
        assert all(all(t[i]-t[i+d]>75*d for d in restart(False))==(lapse==6) for i in indices)
        row,_=test(t,1,0,False)
        assert row['status']=='absent'
    t=[0]
    for q in 16*[6]+12*[-2]+12*[8]+24*[-2]:
        t.append(t[-1]-q*25)
    return t

if __name__=='__main__':
    samples=[('synthetic','control',0,synthetic())]
    with open('profiles.csv') as f:
        for r in csv.DictReader(f):
            if r['status']=='eligible':
                samples.append((r['station'],r['date'],int(r['gap_m']),list(map(int,r['grid_centi_C'].split()))))
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['station','date','setting','type','temperatures'])
    with open('results.csv','w') as f:
        wr=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
        wr.writeheader()
        for station,date,gap,t in samples:
            outcomes={}
            for setting,params in settings.items():
                row,solutions=test(t,*params)
                row.update(station=station,date=date,gap_m=gap,setting=setting)
                wr.writerow(row)
                outcomes[setting]=set(solutions)&{'yes','no'}
                for key,x in solutions.items():
                    out.writerow([station,date,setting,key,' '.join(map(str,x))])
            assert outcomes['zero']<=outcomes['primary']<=outcomes['sparse']
            assert outcomes['full']<=outcomes['primary']
            if 'yes' in outcomes['primary']:assert 'yes' in outcomes['endpoint']
            if 'no' in outcomes['endpoint']:assert 'no' in outcomes['primary']
    with open('witnesses.csv.gz','wb') as w:
        w.write(gzip.compress(buf.getvalue().encode(),mtime=0))
