"""Integer mass bounds and registered field contrasts. Standard library."""
from collections import defaultdict,Counter
from itertools import product,combinations_with_replacement
import csv


def ceil(n,d):
    return -(-n//d)


def signature(h,d,c=80,minimum=15):
    E=sum(h[minimum:])
    S=sum(i*n for i,n in enumerate(h) if i>=minimum)
    a,b=c-d,c+d
    L=sum(h[minimum:a])
    B=sum(h[a:b])
    T=sum(i*h[i] for i in range(a,b))
    return E,S,L,B,T


def bounds(release,key,d,c=80,minimum=15,maximum=100):
    if release=='total':
        E,S=key
        return max(0,ceil(c*E-S,c-minimum)),min(E,(maximum*E-S)//(maximum-c+1))
    E,L,B,*moments=key
    if release=='bracket':
        return L,L+B
    a,b=c-d,c+d
    if release=='global_area':
        H=E-L-B
        S=moments[0]
        tmax=S-minimum*L-b*H
        tmin=S-(a-1)*L-maximum*H
    elif release=='local':
        tmin=tmax=moments[0]
    else:
        raise ValueError(release)
    return L+max(0,ceil(c*B-tmax,d)),L+min(B,((b-1)*B-tmin)//d)


def models(values):
    E,S,L,B,T=values
    return dict(total=(E,S),bracket=(E,L,B),global_area=(E,L,B,S),local=(E,L,B,T))


def small():
    ntests=0
    for d in (1,2,3):
        classes=defaultdict(set)
        samples=0
        for n in range(8):
            for x in combinations_with_replacement(range(1,11),n):
                samples+=1
                L=sum(i<6-d for i in x)
                band=[i for i in x if 6-d<=i<6+d]
                for label,key in models((n,sum(x),L,len(band),sum(band))).items():
                    classes[label,key].add(sum(i<6 for i in x))
        for (label,key),actual in classes.items():
            lo,hi=bounds(label,key,d,6,1,10)
            assert actual==set(range(lo,hi+1))
            ntests+=1
        print('grid',d,'samples',samples,'classes',len(classes))
    print('all contiguous, exact',ntests)


def output(name,header,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def field():
    bins=defaultdict(dict)
    for r in csv.DictReader(open('histograms.csv')):
        for unit in ['km2','cells']:
            g=unit,r['hemisphere'],int(r['month']),int(r['year'])
            i=int(r['percent'])
            assert i not in bins[g]
            bins[g][i]=int(r[unit])
    assert len(bins)==64
    panels={}
    rows=[]
    names=['total','bracket','global_area','local']
    cols=' '.join(x+s for x in names for s in ['_lo','_hi'])
    for key,v in bins.items():
        assert set(v)==set(range(101))
        h=[v[i] for i in range(101)]
        for d in range(1,11):
            released=signature(h,d)
            intervals=tuple(bounds(k,data,d) for k,data in models(released).items())
            M=sum(h[15:80])
            for lo,hi in intervals:
                assert lo<=M<=hi
            total,bracket,world,local=intervals
            assert total[0]<=world[0]<=local[0] and local[1]<=world[1]<=total[1]
            assert bracket[0]<=world[0]<=world[1]<=bracket[1]
            if d==1:
                assert local==(M,M)
            panels[key,d]=M,intervals
            rows.append((*key,d,*released,M,*sum(intervals,())))
    output('levels.csv','unit hemisphere month year delta E S L B T M '+cols,rows)
    shifts=[]
    totals=defaultdict(Counter)
    for unit,hemi,m,yr,d in product(['km2','cells'],['north','south'],[2,5,8,11],[2006,2007,2008],range(1,11)):
        a,x=panels[(unit,hemi,m,yr),d]
        b,y=panels[(unit,hemi,m,yr+1),d]
        true=b-a
        pairs=tuple((l-j,h-i) for (i,j),(l,h) in zip(x,y))
        shifts.append((unit,hemi,m,yr,yr+1,d,true,*sum(pairs,())))
        z=totals[unit,'transition' if yr==2007 else 'control',d]
        z['n']+=1
        z['unchanged_ends']+=sum(row[1]==row[2] for row in (x,y))
        z['local_narrower_ends']+=sum(row[3]!=row[2] for row in (x,y))
        for name,(lo,hi) in zip(names,pairs):
            assert lo<=true<=hi
            tag='identified' if lo>0 or hi<0 else 'ambiguous' if lo<0<hi else 'touches'
            z[name+'_'+tag]+=1
            z[name+'_width_sum']+=hi-lo
        z['local_only']+=int((pairs[-1][0]>0 or pairs[-1][1]<0) and pairs[-2][0]<=0<=pairs[-2][1])
    output('changes.csv','unit hemisphere month first second delta actual '+cols,shifts)
    fields=['n','unchanged_ends','local_narrower_ends','local_only']+[x+'_'+s for x in names for s in ['identified','ambiguous','touches','width_sum']]
    output('summary.csv','unit design delta '+' '.join(fields),
           ((*key,*(v[f] for f in fields)) for key,v in sorted(totals.items())))
    target=[totals['km2','transition',d] for d in range(1,11)]
    print('Primary aggregate allows both signs',target[0]['total_ambiguous'],'of 8')
    print('Delta five unchanged global',target[4]['unchanged_ends'],'narrower local',target[4]['local_narrower_ends'],'of 16')
    print('Local-only identification across delta 2..10',sum(z['local_only'] for z in target[1:]))
    print('Max endpoint error in grid and field containment violation: 0')


if __name__=='__main__':
    small()
    field()
