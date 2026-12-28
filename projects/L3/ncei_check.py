"""Optional same-product NCEI extraction. Cache raw bytes, verify coordinate and precision."""
from pathlib import Path
from urllib.request import urlopen
from datetime import date,timedelta
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from hashlib import sha256
import io,csv,sys
root=Path(sys.argv[1])
root.mkdir(parents=True,exist_ok=True)
sites={'Atl':(39.125,288.125),'Cal':(36.125,235.125),'Jpn':(34.125,141.125),'Aus':(-33.875,152.625)}
def run(site):
    lat,lon=sites[site]
    path=root/(site+'-2021-2022.csv')
    endpoint='https://www.ncei.noaa.gov/erddap/griddap/ncdc_oisst_v2_avhrr_by_time_zlev_lat_lon.csv?sst'
    query=f'[(2021-01-01):1:(2022-12-31)][0][({lat})][({lon}):1:({lon+1.25})]'
    url=endpoint+query.replace('[','%5B').replace(']','%5D')
    if path.exists(): raw=path.read_bytes()
    else:
        with urlopen(url,timeout=115) as f:raw=f.read()
    print(site,raw[:175],flush=True)
    rows=csv.reader(io.StringIO(raw.decode()))
    assert next(rows)==['time','depth','latitude','longitude','sst']
    assert next(rows)[-1]=='Celsius'
    for i in range(730):
        for j in range(6):
            time,z,y,x,t=next(rows)
            assert time==str(date(2021,1,1)+timedelta(days=i))+'T12:00:00Z'
            assert float(z)==0 and float(y)==lat and float(x)==lon+0.25*j
            if t!='NaN':
                v=Decimal(t)*100
                assert abs(v-round(v))<Decimal('0.001')
    assert next(rows,None) is None
    path.write_bytes(raw)
    print(site,url,sha256(raw).hexdigest(),flush=True)
with ThreadPoolExecutor(2) as pool:
    tasks={s:pool.submit(run,s) for s in sites}
    for site,task in tasks.items():
        try:task.result()
        except Exception as err:print(site,repr(err),flush=True)
