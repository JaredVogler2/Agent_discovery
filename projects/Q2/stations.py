"""Reproduce the public-coordinate selection without downloading time series."""
import math,csv,hashlib,urllib.request,sys

def coords(lat,lon):
    E=6371*math.radians((float(lon)+180)%360-180+120.43)*math.cos(math.radians(35.9))
    N=6371*math.radians(float(lat)-35.9)
    t=math.radians(320)
    return E,N,E*math.cos(t)-N*math.sin(t),E*math.sin(t)+N*math.cos(t)

def fetch():
    url='https://geodesy.unr.edu/NGLStationPages/DataHoldings.txt'
    data=urllib.request.urlopen(url,timeout=60).read()
    print(url,len(data),hashlib.sha256(data).hexdigest())
    rows=[]
    for line in data.decode('latin1').splitlines()[1:]:
        f=line.split()
        if not f:continue
        E,N,x,y=coords(*f[1:3])
        if abs(x)>80 or abs(y)>80 or x==0:continue
        if f[7]>'2020-01-01' or f[8]<'2023-01-01' or int(f[10])<1000:continue
        rows.append([*f[:3],f[7],f[8],int(f[10])])
    with open('stations.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('code latitude longitude begin end num'.split())
        w.writerows(sorted(rows))

def select():
    with open('stations.csv') as f:
        src=list(csv.DictReader(f))
    assert len(src)==len({r['code'] for r in src})
    for width in (50,65,80):
        sites={}
        for r in sorted(src,key=lambda z:(-int(z['num']),z['code'])):
            E,N,x,y=coords(r['latitude'],r['longitude'])
            if max(abs(x),abs(y))>width or x==0:continue
            if any(math.hypot(E-u[0],N-u[1])<1 for u in sites.values()):continue
            sites[r['code']]=E,N,x,y
        chosen={'peak':[],'spread':[],'near':[]}
        for sign in (-1,1):
            side=[i for i,z in sites.items() if z[2]*sign>0]
            def order(i):
                x=sites[i][2]
                return -abs(math.atan(x/2)-math.atan(x/12)),i
            top=sorted(side,key=order)
            far=sorted((i for i in top[2:] if abs(sites[i][2])>=20),key=lambda i:(-abs(sites[i][2]),i))
            if len(top)<4 or len(far)<2:break
            chosen['peak']+=top[:4]
            chosen['spread']+=top[:2]+far[:2]
            chosen['near']+=sorted(side,key=lambda i:(math.hypot(*sites[i][:2]),i))[:4]
        else:
            print('window_km',width,'eligible_before_window',len(src),'retained',len(sites))
            with open('design.csv','w') as f:
                w=csv.writer(f,lineterminator='\n')
                w.writerow(['code','E','N','normal','along',*chosen])
                for i,z in sorted(sites.items()):
                    w.writerow([i,*z,*(int(i in keys) for keys in chosen.values())])
            return
    raise ValueError('insufficient sites')

if __name__=='__main__':
    if 'download' in sys.argv:fetch()
    select()
