"""Paired EFN stage screening. Run with local normalized file from retrieve.py."""
import csv,sys
from collections import Counter
from earth import box,scalar,EPS,free_corners

def eligible(r):
    fields=['Phi-beg','H-beg','Phi-max','H-max','Vinf','e_Vinf','Vmax']
    return (all(r[k].strip() for k in fields)
        and all(float(r[k])>0 for k in ['H-beg','H-max','Vinf','Vmax'])
        and float(r['e_Vinf'])>=0)

def stage(r,initial,error,extra,rotate):
    if initial:
        speed=box(float(r['Vinf']),.0005+error*float(r['e_Vinf']))
        lat=box(float(r['Phi-beg']),.00005)
        h=box(float(r['H-beg']),.005)
    else:
        speed=box(float(r['Vmax']),.05+extra)
        lat=box(float(r['Phi-max']),.0005)
        h=box(float(r['H-max']),.05)
    out=scalar(speed,lat,h,rotate)
    if rotate:
        free_corners(speed,lat,h,out)
    return out

def run(path):
    with open(path) as f:
        raw=list(csv.DictReader(f))
    assert len(raw)==824 and len({r['Code'] for r in raw})==824
    usable=[r for r in raw if eligible(r)]
    print('full',Counter(r['Obs.date'][:4] for r in raw))
    print('paired',Counter(r['Obs.date'][:4] for r in usable))
    print('naive peak speed <11.2, =11.2',sum(float(r['Vmax'])<11.2 for r in usable),
          sum(float(r['Vmax'])==11.2 for r in usable))
    outcomes=[]
    witnesses=[]
    for model,e,extra,rotate in [('primary',1,0,True),('no_rotation',1,0,False),
                                  ('initial3',3,0,True),('peak05',1,.5,True),('both',3,.5,True)]:
        pairs=[]
        for r in usable:
            a,b=[stage(r,start,e,extra,rotate) for start in (True,False)]
            pairs.append((r['Obs.date'][:4],a,b))
            if a['sign']=='+' and b['sign']=='-':
                witnesses.append(dict(model=model,code=r['Code'],initial_margin_floor=a['low'],
                    peak_margin_ceiling=b['high'],initial_energy_floor=a['emin'],peak_energy_ceiling=b['emax']))
        for year in ['all','2017','2018']:
            block=[(a,b) for y,a,b in pairs if y==year or year=='all']
            counts=Counter(a['sign']+b['sign'] for a,b in block)
            out=dict(model=model,year=year,n=len(block),negative=sum(b['sign']=='-' for a,b in block),
                     reversed=counts['+-'],initial_uncertain=sum(a['sign']=='?' for a,b in block),
                     peak_uncertain=sum(b['sign']=='?' for a,b in block))
            for u in (.5,1,2,4):
                out['remaining_'+str(u)]=sum(b['need']>u+EPS for a,b in block)
            for i,aa in zip('PNQ','+-?'):
                for j,bb in zip('PNQ','+-?'):
                    out[i+j]=counts[aa+bb]
            print(model,year,out['n'],out['negative'],out['reversed'],sorted(counts.items()))
            outcomes.append(out)
    for name,data in [('stage',outcomes),('witness',witnesses)]:
        with open(name+'.csv','w') as f:
            if data:
                w=csv.DictWriter(f,list(data[0]),lineterminator='\n')
                w.writeheader()
                w.writerows(data)
if __name__=='__main__':
    run(sys.argv[1])
