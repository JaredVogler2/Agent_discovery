import csv
import numpy as np
from itertools import groupby
from moments import matrix

def panel():
    with open('panel.csv') as f:
        data=list(csv.DictReader(f))
    for idx,records in groupby(data,key=lambda z:int(z['idx'])):
        rows=list(records)
        assert len(rows)==21
        valid=[]
        total=[]
        all_positive=True
        details=[]
        for z in rows:
            S,df,f,D=map(float,[z[k] for k in ('waveEnergyDensity','waveBandwidth','waveFrequency','waveMeanDirection')])
            a,b,c,d=(float(z['wave'+k+'Value']) for k in ('A1','B1','A2','B2'))
            m1,m2=complex(a,b),complex(c,d)
            angle=abs((np.angle(m1,deg=True)-D+180)%360-180)
            ev=np.linalg.eigvalsh(matrix(m1,m2))[0] if np.isfinite([a,b,c,d]).all() else np.nan
            ok=S>0 and np.isfinite(S) and df>0 and z['waveFrequencyFlagPrimary']=='1'
            if ok:
                total.append(S*df/f)
            all_positive &= S>=0 and np.isfinite(S)
            good=(ok and max(map(abs,[a,b,c,d]))<=1 and 0<=D<=360 and
                  (abs(m1)<=.05 or angle<=1) and ev>1e-6)
            details.append((idx,int(z['bin']),angle,ev,int(good)))
            if good:
                valid.append((int(z['bin']),m1,m2,S*df/f))
        coverage=sum(t[-1] for t in valid)/sum(total) if total else 0.
        accept=rows[0]['waveFlagPrimary']=='1' and all_positive and coverage>=.95
        yield idx,int(rows[0]['waveTime']),coverage,int(accept),details,valid

if __name__=='__main__':
    with open('qc.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('idx bin angle_error lambda_min bin_valid coverage accept'.split())
        for idx,t,r,ok,details,valid in panel():
            print(idx,t,r,ok,len(valid),max(a[2] for a in details),min(a[3] for a in details))
            for row in details:
                w.writerow([*row,r,ok])
