"""Independent sufficient signs using Lipschitz bounds on position, aggregate only."""
import csv,sys
from collections import Counter
from math import sin,cos,radians,hypot,sqrt
a=6378.137
e2=1-(1-1/298.257223563)**2
omega=7.292115e-5
def geometry(lat,alt,dl,dh):
    p=radians(lat)
    N=a/sqrt(1-e2*sin(p)**2)
    R=(N+alt)*cos(p)
    r=hypot(R,((1-e2)*N+alt)*sin(p))
    # Norm of latitude derivative is meridian curvature radius plus altitude.
    assert -1<alt<200
    pad=dh+6700*radians(dl)
    return R,pad,sqrt(797200.8836/(r-pad)),sqrt(797200.8836/(r+pad))

count=Counter()
for row in csv.DictReader(open('jpl.csv')):
    if not all(row[k] for k in ('vx','vy','vz','lat','lon','alt')):continue
    year=int(row['date'][:4])
    if not 2015<=year<=2025:continue
    R,pad,esc_hi,esc_lo=geometry(float(row['lat']),float(row['alt']),.05,.2)
    lon=radians(float(row['lon']))*(1 if row['lon-dir']=='E' else -1)
    vx,vy,vz=[float(row[k]) for k in ('vx','vy','vz')]
    size=hypot(abs(vx-omega*R*sin(lon))+.05,abs(vy+omega*R*cos(lon))+.05,abs(vz)+.05)
    count['complete']+=1
    count['negative']+=size+omega*(pad+R*radians(.05))<esc_lo-1e-8
print('JPL',sorted(count.items()))
count=Counter()
for row in csv.DictReader(open(sys.argv[1])):
    try:
        lat,h,lat2,h2,v,ev,v2=[float(row[k]) for k in ('Phi-beg','H-beg','Phi-max','H-max','Vinf','e_Vinf','Vmax')]
    except ValueError: continue
    if min(h,h2,v,v2)<=0 or ev<0: continue
    y=row['Obs.date'][:4]
    R,pad,hi,_=geometry(lat,h,.00005,.005)
    early=v-ev-.0005-omega*(R+pad)>hi+1e-8
    R,pad,_,lo=geometry(lat2,h2,.0005,.05)
    late=v2+.05+omega*(R+pad)<lo-1e-8
    count[y,'complete']+=1
    count[y,'negative']+=late
    count[y,'reversal']+=late and early
print('EFN',sorted(count.items()))

