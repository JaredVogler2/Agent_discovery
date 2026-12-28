"""Exact interval matching in shaft-order units."""
from fractions import Fraction as F
import csv,sys
from collections import Counter,defaultdict

NOM=(F('5.4152'),F('3.5848'))
ANCH=(2,3)
OPTIONS={'main':{},'halfband':dict(slip=5),'wideband':dict(slip=30),
         'halfbin':dict(scale=F(1,2)),'twobin':dict(scale=2),
         'ratio4':dict(threshold=4),'ratio8':dict(threshold=8),'m2':dict(side=2)}
PAIRS={'companion':(3,2),'double':(4,6),'base':(1,1)}

def bands(slip):
    return [(b*(1000-slip)/1000,b*(1000+slip)/1000) for b in NOM]

def match(interval,k,y,eps,m=0):
    lo,hi=interval
    a,b=max(lo,(y-m-eps)/k),min(hi,(y-m+eps)/k)
    return (a,b) if a<=b else None

def call(eligible):
    return 'I' if eligible[0] and not eligible[1] else 'O' if eligible[1] and not eligible[0] else '-'

def evaluate(raw,rpm,slip=15,scale=1,threshold=6,side=1):
    unit=F(15)/F(rpm)
    eps=unit*scale
    band=bands(slip)
    lines=[(a,-j,j*unit) for j,a,b in raw]
    good=[line for line,(_,a,b) in zip(lines,raw) if a>=threshold*b]
    fund=[max([a for a,_,y in lines if match(I,1,y,eps)],default=0) for I in band]
    ratio=call((fund[0]>fund[1],fund[1]>fund[0]))
    anchors=[line for line in good if any(match(I,k,line[2],eps) for I,k in zip(band,ANCH))]
    candidates=[] if not anchors else [match(I,k,max(anchors)[2],eps) for I,k in zip(band,ANCH)]
    shared=len(candidates)==2 and all(candidates)
    result=[ratio,-max(anchors)[1] if anchors else '',int(shared)]
    for pair in PAIRS.values():
        wins=[[],[]]
        if shared:
            for i in range(2):
                for _,neg,y in good:
                    if match(candidates[i],pair[i],y,eps) and not any(
                        match(candidates[1-i],k,y,eps,m) for k in range(1,8) for m in range(-side,side+1)):
                        wins[i].append(str(-neg))
        result+=[call(wins),' '.join(wins[0]),' '.join(wins[1])]
    return result

def analyze(part):
    lines=defaultdict(list)
    with open(f'peaks{part}.csv') as f:
        for i,j,a,b in list(csv.reader(f))[1:]:
            lines[i].append((int(j),float(a),float(b)))
    with open(f'runs{part}.csv') as f:runs=list(csv.DictReader(f))
    print('files',len(runs),Counter(r['status'] for r in runs),'zero background',
          sum(b==0 for seq in lines.values() for _,_,b in seq))
    print('eligible shared correct wrong correct_I correct_O doubled_calls fundamental_correct fundamental_wrong larger_correct larger_wrong larger_shared_correct')
    with open(f'calls{part}.csv','w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('scenario id label larger anchor shared companion I3 O2 double I4 O6 base I1 O1'.split())
        for key,kwargs in OPTIONS.items():
            groups=defaultdict(Counter)
            for r in runs:
                if r['status']!='ok':continue
                res=evaluate(lines[r['id']],r['rpm'],**kwargs)
                label=r['label']
                truth=label[0]
                w.writerow([key,r['id'],label,*res])
                larger,anchor,shared,comp,_,_,double,_,_,base=res[:10]
                for g in [truth,'ball' if truth=='B' else 'race',r['load']+('B' if truth=='B' else 'R')]:
                    items=[1,shared,comp==truth,comp not in ('-',truth),comp==truth=='I',
                           comp==truth=='O',double!='-',base==truth,base not in ('-',truth),
                           larger==truth,larger not in ('-',truth),shared and larger==truth]
                    for k,v in enumerate(items):groups[g][k]+=int(v)
            for g,ctr in sorted(groups.items()):
                if key=='main' or g in ('race','ball'):print(key,g,*ctr.values())

if __name__=='__main__':analyze(int(sys.argv[1]))
