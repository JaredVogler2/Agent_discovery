"""Compare geodesic quadrilaterals with the scale at the cell center."""
import csv,sys
from collections import Counter,defaultdict
from pathlib import Path
from prepare import DIRS,Dataset,Proj,gather,sources
from analyze import signature,models,bounds

n=int(sys.argv[2]) if len(sys.argv)>2 else 1
assert n in (1,8)
prefix='area' if n==1 else 'curved'
corners=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]
edge=[(12500*(a+(x-a)*i/n),12500*(b+(y-b)*i/n))
      for (a,b),(x,y) in zip(corners,corners[1:]) for i in range(n)]
files=gather(Path(sys.argv[1]))
original=defaultdict(lambda:[0]*101)
counts=defaultdict(Counter)
for r in csv.DictReader(open('histograms.csv')):
    key=r['hemisphere'],int(r['year']),int(r['month'])
    original[key][int(r['percent'])]=int(r['km2'])
    counts[key][int(r['percent'])]=int(r['cells'])
alt=defaultdict(lambda:[0]*101)
for hemi,(_,epsg,shape) in DIRS.items():
    src=dict(sources(hemi))
    with Dataset(files[src.pop('ancillary')]) as grid:
        x,y,lon,lat,surface=[grid.value(k)[1] for k in ('x','y','longitude','latitude','surface_type')]
        holes=grid.value('polehole_bitmask')[1] if hemi=='north' else [0]*len(surface)
    months={}
    for label,path in src.items():
        with Dataset(files[path]) as data:
            months[hemi,int(label[:4]),int(label[4:])]=data.value('cdr_seaice_conc_monthly')[1]
    projection=Proj(epsg)
    geod=projection.crs.get_geod()
    scale=projection.get_factors(lon,lat).areal_scale
    valid={}
    errors=[]
    for i,code in enumerate(surface):
        if code!=50 or int(holes[i])&24 or any(not 0<=m[i]<=100 for m in months.values()):continue
        iy,ix=divmod(i,len(x))
        a,b=x[ix],y[iy]
        lng,phi=projection([a+dx for dx,dy in edge],[b+dy for dx,dy in edge],inverse=True)
        corner=abs(geod.polygon_area_perimeter(lng,phi)[0])/1e6
        center=625/scale[i]
        valid[i]=round(center),round(corner)
        errors.append(abs(corner/center-1))
    print(hemi,len(valid),'max relative error',max(errors),'changed weights',sum(a!=b for a,b in valid.values()))
    for key,m in months.items():
        base=[0]*101
        assert Counter(m[i] for i in valid)==counts[key]
        for i,(a,b) in valid.items():
            base[int(m[i])]+=a
            alt[key][int(m[i])]+=b
        assert base==original[key]

def limits(hist,d):
    result={n:bounds(n,key,d) for n,key in models(signature(hist,d)).items()}
    m=sum(hist[15:80])
    assert all(lo<=m<=hi for lo,hi in result.values())
    result['actual']=(m,m)
    return result

def sign(lower,upper):
    return int(lower>0)-int(upper<0)

with open(prefix+'_comparison.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow('hemisphere end_year month delta method center_min center_max corner_min corner_max sign_changed'.split())
    seen=Counter()
    changed=Counter()
    for h,y,m in sorted(original):
        if y==2006:continue
        for d in range(1,11):
            intervals=defaultdict(list)
            for panel in (original,alt):
                old=limits(panel[h,y-1,m],d)
                new=limits(panel[h,y,m],d)
                for name,(lo,hi) in new.items():
                    if name in ('total','actual') and d!=1:continue
                    intervals[name].append((lo-old[name][1],hi-old[name][0]))
            for method,(u,v) in intervals.items():
                diff=int(sign(*u)!=sign(*v))
                seen[method]+=1
                changed[method]+=diff
                writer.writerow([h,y,m,d,method,*u,*v,diff])
    print('evaluated',dict(seen),'changed',dict(changed))
