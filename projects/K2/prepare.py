"""Regenerate NOAA/NSIDC v6 histograms. Linux libnetcdf and pyproj required."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from ctypes import CDLL,byref,c_int,c_double,c_size_t,c_char_p
from ctypes.util import find_library
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from time import sleep
from math import prod
import csv
from pyproj import Proj

ROOT='https://noaadata.apps.nsidc.org/NOAA/G02202_V6/'
MONTHS=(2,5,8,11)
DIRS={'north':('psn25',3411,(448,304)),'south':('pss25',3412,(332,316))}
net=CDLL(find_library('netcdf'))
net.nc_strerror.restype=c_char_p


def check(code):
    if code:
        raise ValueError(net.nc_strerror(code).decode())


class Dataset:
    def __init__(self,p):
        self.id=c_int()
        check(net.nc_open(str(p).encode(),0,byref(self.id)))
    def __enter__(self):
        return self
    def __exit__(self,*args):
        check(net.nc_close(self.id))
    def value(self,name):
        var=c_int()
        check(net.nc_inq_varid(self.id,name.encode(),byref(var)))
        nd=c_int()
        check(net.nc_inq_varndims(self.id,var,byref(nd)))
        dims=(c_int*nd.value)()
        check(net.nc_inq_vardimid(self.id,var,dims))
        shape=[]
        for dim in dims:
            size=c_size_t()
            check(net.nc_inq_dimlen(self.id,dim,byref(size)))
            shape.append(size.value)
        values=(c_double*prod(shape))()
        check(net.nc_get_var_double(self.id,var,values))
        return tuple(shape),list(values)


def sources(hemi):
    grid=DIRS[hemi][0]
    yield 'ancillary',f'ancillary/G02202-ancillary-{grid}-v06r00.nc'
    for y in range(2006,2010):
        for m in MONTHS:
            label=f'{y}{m:02d}'
            platform='F13' if y<=2007 else 'F17'
            yield label,f'{hemi}/monthly/sic_{grid}_{label}_{platform}_v06r00.nc'


def retrieve(folder,rel):
    p=folder/Path(rel).name
    if not p.exists():
        for i in range(3):
            try:
                with urlopen(ROOT+rel,timeout=40) as f:
                    data=f.read()
                if not data.startswith(b'\x89HDF'):
                    raise ValueError('Unexpected file type')
                p.write_bytes(data)
                break
            except OSError:
                if i==2:
                    raise
                sleep(i+1)
    return p,sha256(p.read_bytes()).hexdigest()


def gather(folder):
    files=[rel for h in DIRS for _,rel in sources(h)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        found=dict(zip(files,pool.map(lambda rel:retrieve(folder,rel),files)))
    if Path('checksums.csv').exists():
        expected={r['url']:r['sha256'] for r in csv.DictReader(open('checksums.csv'))}
        if expected!={ROOT+k:v[1] for k,v in found.items()}:
            raise ValueError('Checksums changed. Review source versions.')
    with open('checksums.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['url','sha256'])
        w.writerows((ROOT+rel,digest) for rel,(p,digest) in found.items())
    return {rel:p for rel,(p,digest) in found.items()}


def read(hemi,files):
    _,epsg,shape=DIRS[hemi]
    items=dict(sources(hemi))
    with Dataset(files[items.pop('ancillary')]) as nc:
        def load(key):
            dimensions,values=nc.value(key)
            assert dimensions==shape
            return values
        lat=load('latitude')
        lon=load('longitude')
        ocean=load('surface_type')
        pole=load('polehole_bitmask') if hemi=='north' else [0]*len(ocean)
        xy=[nc.value(k) for k in ['x','y']]
    assert all(abs(abs(v[i+1]-v[i])-25000)<1e-6 for _,v in xy for i in range(len(v)-1))
    sign=1 if hemi=='north' else -1
    assert all(0<sign*x<=90 for x in lat)
    proj=Proj(f'EPSG:{epsg}')
    factors=proj.get_factors(lon,lat)
    area=[round(625/x) for x in factors.areal_scale]
    assert min(area)>0 and max(area)<700
    valid={i for i,s in enumerate(ocean) if s==50}
    water=len(valid)
    valid={i for i in valid if not int(pole[i]) & 24}
    outside_pole=len(valid)
    months={}
    for label,rel in items.items():
        with Dataset(files[rel]) as nc:
            assert xy==[nc.value(k) for k in ['x','y']]
            dim,values=nc.value('cdr_seaice_conc_monthly')
            assert dim==(1,*shape) and all(x==int(x) for x in values)
            months[label]=list(map(int,values))
            valid={i for i in valid if 0<=values[i]<=100}
    print(hemi,'cells',prod(shape),'ocean',water,'outside pole',outside_pole,
          'common',len(valid),'km2',sum(area[i] for i in valid),
          'cell range',min(area[i] for i in valid),max(area[i] for i in valid))
    for label,values in months.items():
        counts=Counter(values[i] for i in valid)
        km=Counter()
        for i in valid:
            km[values[i]]+=area[i]
        for value in range(101):
            yield hemi,label[:4],label[4:],value,counts[value],km[value]


def generate(folder):
    files=gather(folder)
    rows=[row for hemi in DIRS for row in read(hemi,files)]
    with open('histograms.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['hemisphere','year','month','percent','cells','km2'])
        w.writerows(rows)


if __name__=='__main__':
    with TemporaryDirectory() as work:
        generate(Path(work))
