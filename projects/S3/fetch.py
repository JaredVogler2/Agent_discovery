"""Extract finite masks only. No analysis of measured SST magnitudes."""
import csv, hashlib, subprocess, sys
from urllib.parse import quote
from math import isfinite

def retrieve(legacy):
    ds, var, start = (('erdMH1sstd1day','sst',2016) if legacy else
                      ('erdMH1sstd1dayR20190','sstMasked',2020))
    base='https://coastwatch.pfeg.noaa.gov/erddap/griddap/'+ds+'.csv?'
    masks=[]
    provenance=[]
    for year in [start,start+1]:
        for basin,lat,lon in [('Atlantic',1296,2592),('Pacific',1344,960)]:
            spec=f'{var}[({year}-01-01T12:00:00Z):7:({year}-12-31T12:00:00Z)][{lat-4}:{lat+4}][{lon-8}:{lon+8}]'
            url=base+quote(spec,safe='')
            body=subprocess.check_output(['curl','-fsSL','--retry','3','--max-time','120',url])
            rows=list(csv.reader(body.decode().splitlines()))
            assert rows[0]==['time','latitude','longitude',var] and (len(rows)-2)%153==0
            dates=set()
            for a in range(2,len(rows),153):
                frame=rows[a:a+153]
                t=frame[0][0]
                assert all(row[0]==t for row in frame)
                if int(t[:4])!=year:continue
                assert t not in dates
                dates.add(t)
                yy=sorted(set(r[1] for r in frame),key=float,reverse=True)
                xx=sorted(set(r[2] for r in frame),key=float)
                assert len(yy)==9 and len(xx)==17
                assert [(y,x) for _,y,x,_ in frame]==[(y,x) for y in yy for x in xx]
                bits=''.join('1' if isfinite(float(r[3])) else '0' for r in frame)
                masks.append([basin,t,bits])
            assert dates
            provenance.append([basin,year,url,hashlib.sha256(body).hexdigest(),' '.join(yy),' '.join(xx)])
            print(basin,year,len(dates),flush=True)
    for name,head,data in [('masks',['basin','time','rows'],masks),
                           ('inputs',['basin','year','url','sha256','latitude','longitude'],provenance)]:
        with open(name+'.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([head]+data)

if __name__=='__main__':retrieve('--legacy' in sys.argv)
