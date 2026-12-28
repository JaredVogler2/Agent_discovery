"""NOAA PSL annual OISST subset. Dates refer to daily analyses, not instants."""
import netCDF4 as nc
import numpy as np
from datetime import date,timedelta
from pathlib import Path
import hashlib,sys,csv
from psl_fetch import annual

sites={'Atl':(39.125,288.125),'Cal':(36.125,235.125),'Jpn':(34.125,141.125),'Aus':(-33.875,152.625)}
def extract(p,y):
    with nc.Dataset(p) as ds:
        assert ds['sst'].dimensions==('time','lat','lon') and ds['sst'].units=='degC'
        lat,lon=ds['lat'][:],ds['lon'][:]
        coords={}
        for site,(a,b) in sites.items():
            i,j=int(np.argmin(abs(lat-a))),int(np.argmin(abs(lon-b)))
            assert lat[i]==a and np.array_equal(lon[j:j+6],b+np.arange(6)/4)
            coords[site]=(i,j)
        dates=nc.num2date(ds['time'][:],ds['time'].units)
        assert len(dates)==(date(y+1,1,1)-date(y,1,1)).days
        for k,stamp in enumerate(dates):
            day=date(y,1,1)+timedelta(days=k)
            assert stamp.strftime('%Y-%m-%d')==str(day)
            layer=ds['sst'][k]
            for site,(i,j) in coords.items():
                values=layer[i,j:j+6].astype(float)*100
                assert not np.ma.getmaskarray(values).any()
                assert np.max(abs(np.rint(values)-values))<0.001
                yield [site,day,*np.rint(np.asarray(values)).astype(int)]

if __name__=='__main__':
    root=Path(sys.argv[1])
    rows=[]
    files=[]
    for y in range(1992,1999):
        p=root/f'{y}.nc'
        with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
        files.append([y,annual(y),digest,p.stat().st_size])
        rows.extend(extract(p,y))
        print(y,len(rows),flush=True)
    with open(root/'annual.csv','w') as f:
        csv.writer(f,lineterminator='\n').writerows([['year','url','sha256','bytes'],*files])
    with open(root/'historical.csv','w') as f:
        csv.writer(f,lineterminator='\n').writerows([['site','date','c0','c1','c2','c3','c4','c5'],*sorted(rows)])
