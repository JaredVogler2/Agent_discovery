"""Screen full scans, retain only ±11-scan neighborhoods of pressure crossings."""
from pathlib import Path
import numpy as np
import csv,gzip,io,hashlib,re,sys
from fetch import page

def extract(path,meta):
    data=path.read_bytes()
    meta.update(name=path.name,sha256=hashlib.sha256(data).hexdigest())
    head,body=data.split(b'*END*',1)
    head=head.decode('latin1')
    def grab(p):
        v=re.search(p,head)
        if not v:raise ValueError('absent '+p)
        return v[1].strip()
    def coord(label):
        d,m,h=grab('NMEA '+label+r' = ([^\n]+)').split()
        return (float(d)+float(m)/60)*(-1 if h in 'SW' else 1)
    if 'Sea-Bird SBE 9 Data File:' not in head or '# file_type = ascii' not in head:raise ValueError('header')
    meta.update(lat=coord('Latitude'),lon=coord('Longitude'),start=grab(r'# start_time = ([^\n]+)'),
                tc=grab(r'\* Temperature SN = (\d+)'),cc=grab(r'\* Conductivity SN = (\d+)'),
                interval=float(grab(r'# interval = seconds: ([.\d]+)')),
                primary=float(grab(r'advance primary conductivity\s+([.\d]+) seconds')),
                secondary=float(grab(r'advance secondary conductivity\s+([.\d]+) seconds')))
    if abs(meta['interval']-1/24)>1e-6 or (meta['primary'],meta['secondary'])!=(.073,.073):
        raise ValueError('timing metadata')
    labels={z:int(j) for j,z in re.findall(r'# name (\d+) = ([^:]+):',head)}
    wanted='scan timeM prDM t090C sal00 t190C sal11 flag'.split()
    m=np.loadtxt(io.BytesIO(body),usecols=[labels[k] for k in wanted])
    if len(m)!=int(grab(r'# nvalues = (\d+)')):raise ValueError('length')
    scan,time,p,t,s,u,v,flag=m.T
    err=np.max(abs((time-time[0])*60-(scan-scan[0])/24))
    meta.update(rows=len(m),first=int(scan[0]),last=int(scan[-1]),timing_error=round(float(err),8))
    if not np.all(np.diff(scan)==1) or scan[0]!=int(scan[0]) or not err<=.1:raise ValueError('scan timing')
    valid=(flag==0)&(p>=-5)&(p<=7000)
    for z in (t,u):valid&=(z>=-2)&(z<=35)
    for z in (s,v):valid&=(z>=15)&(z<=40)
    if not valid.any():raise ValueError('no good scans')
    stop=np.argmax(np.where(valid,p,-np.inf))
    meta.update(maxP=p[stop],peakScan=int(scan[stop]))
    if p[stop]<40:raise ValueError('shallow')
    crossings=np.where((p[:stop]<10)&(p[1:stop+1]>=10))[0]
    if not len(crossings):raise ValueError('no downcrossing')
    start=crossings[-1]+1
    meta['startScan']=int(scan[start])
    centers={}
    for j in range(10,int(min(p[stop]-2,200))+1):
        i=start+np.argmax(p[start:stop+1]>=j)
        if i<11 or i+11>stop or not np.all(valid[i-11:i+12]):continue
        if p[i]>j+.25 or p[i+3]<=p[i-3]:continue
        centers[j]=i
    edges=[j for j in centers if j+1 in centers and .35<=(centers[j+1]-centers[j])/24<=5]
    meta.update(levels=len(centers),edges=len(edges))
    if len(edges)<20:raise ValueError('few edges')
    for j,i in centers.items():
        yield [path.stem,j,int(j in edges),int(scan[i]),*[' '.join(map(str,a)) for a in m[i-11:i+12,1:-1].T]]

def save(c):
    logs=[]
    paths=sorted((Path('inputs')/str(c)).glob('*.cnv'),key=lambda p:p.name.lower())
    assert len(paths)=={18:13,20:13,21:12}[c]
    with gzip.GzipFile(f'raw{c}.csv.gz','wb',mtime=0) as f,io.TextIOWrapper(f) as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('cast j edge scan timeM pressure t0 s0 t1 s1'.split())
        for path in paths:
            meta={'url':page(c)+path.name}
            try:
                rows=list(extract(path,meta))
                w.writerows(rows)
                meta['status']='ok'
            except (ValueError,KeyError) as e:
                meta['status']=str(e)
            logs.append(meta)
            print(path.name,meta['status'])
    with open(f'log{c}.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in logs for k in row)),lineterminator='\n')
        w.writeheader()
        w.writerows(logs)

if __name__=='__main__':
    for c in map(int,sys.argv[1:]):save(c)
