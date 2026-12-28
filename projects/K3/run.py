"""Use cached observations, one phase at a time."""
import gzip,csv,sys
from pathlib import Path
from design import dev,test
from scores import *

def read(phase):
    days=dev if phase=='dev' else dev+test
    values={d:np.full((6,1440,3),np.nan) for d in days}
    prefix='dev_' if phase=='dev' and not Path('raw.csv.gz').exists() else ''
    with gzip.open(prefix+'raw.csv.gz','rt') as f:
        for row in csv.DictReader(f):
            if row['day'] in values:
                values[row['day']][sites.index(row['site']),int(row['minute'])]=[float(row[k] or 'nan') for k in 'XYZ']
    coords={}
    with open(prefix+'sources.csv') as f:
        for row in csv.DictReader(f):
            if row['day'] not in days: continue
            pair=(round(float(row['lon']),6),round(float(row['lat']),6))
            assert coords.setdefault(row['site'],pair)==pair
    return values,np.array([coords[s] for s in sites])

def screen(data,phase):
    accepted={}
    with open(phase+'_audit.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['day','hour','excluded_sites'])
        for day in dev if phase=='dev' else test:
            for t in range(0,1440,360):
                block=data[day][:,t:t+360,:]
                diff=np.diff(block,axis=1,prepend=block[:,:1])
                bad=[s for s,v,x in zip(sites,block,diff) if not np.all(np.abs(v)<90000)
                     or np.linalg.matrix_rank(center(x[1:]))<3]
                w.writerow([day,t//60,' '.join(bad)])
                if not bad: accepted[day,t//60]=diff
    print(phase,'accepted',len(accepted))
    assert len(accepted)>=4 and len({d for d,h in accepted})>=2
    return accepted

def angle(block):
    eigen=np.linalg.eigvalsh(np.cov(block[0,core,:2].T))
    return eigen[0]/eigen[1]

def analyze(phase):
    assert phase in ('dev','test')
    if phase=='test': assert Path('dev.csv').exists()
    data,pos=read(phase)
    if phase=='dev':
        training=screen(data,'dev')
        accepted=training
    else:
        with open('dev_audit.csv') as f:
            training={(r['day'],int(r['hour'])):None for r in csv.DictReader(f) if not r['excluded_sites']}
        for d,h in training:
            v=data[d][:,60*h:60*h+360]
            training[d,h]=np.diff(v,axis=1,prepend=v[:,:1])
        accepted=screen(data,'test')
    fit=train(training.values())
    matrices=projectors(pos)
    radii={k:radius(p) for k,p in matrices.items()}
    print('radii',radii)
    med=np.median([angle(x) for x in accepted.values()])
    print('diversity median',med)
    with open(phase+'.csv','w') as f, open(phase+'_lags.csv','w') as out:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('day hour perturb score decoder ratio bin injection call norm qualified'.split())
        z=csv.writer(out,lineterminator='\n')
        z.writerow(['day','hour','perturb','score','injection']+[sites[i]+'_'+sites[j] for i,j in pairs])
        for (day,hour),v in accepted.items():
            ratio=angle(v)
            for perturb in (['base'] if phase=='dev' else ['base','mix','filter','lon','lat']):
                lag=score(v,fit,pos,perturb)
                if perturb=='base': original=lag['S']
                if perturb=='mix': print(day,hour,'S lag differences',np.sum(original!=lag['S']))
                for key,y in lag.items():
                    for name,t in zip(names,y): z.writerow([day,hour,perturb,key,name,*t])
                    for model,P in matrices.items():
                        labels,d=solve(y,P)
                        for name,j,r in zip(names,labels,d):
                            w.writerow([day,hour,perturb,key,model,format(ratio,'.10f'),
                              'high' if ratio>=med else 'low',name,names[j],format(r,'.10f'),int(r<radii[model])])
if __name__=='__main__':
    analyze(sys.argv[1])
