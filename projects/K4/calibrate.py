"""Take public image mask and PRF metadata, skipping all stellar time series."""
from pathlib import Path
import csv,sys,gzip,hashlib,re,json,time
from urllib.request import urlopen
from math import prod,hypot
from concurrent.futures import ThreadPoolExecutor
import numpy as np

ROOT='https://archive.stsci.edu/missions/kepler/'
IDS=['011442793','008462852']


def fetch(cache,url):
    f=cache/url.split('/')[-1]
    if not f.exists():
        for tries in range(3):
            try:
                with urlopen(url,timeout=90) as stream:
                    raw=stream.read()
                f.write_bytes(raw)
                break
            except Exception:
                if tries==2: raise
                time.sleep(2)
    return f.read_bytes()


def fits(raw):
    """Simple uncompressed FITS image reader specific to these two products."""
    off=0
    while off<len(raw):
        head={}
        while True:
            card=raw[off:off+80].decode('ascii')
            assert len(card)==80
            off+=80
            if card[:8].strip()=='END': break
            if card[8:10]=='= ':
                value=card[10:].split('/')[0].strip()
                if value.startswith("'"):
                    value=value.strip("' ")
                elif value not in ['T','F','']:
                    value=float(value)
                head[card[:8].strip()]=value
        off=2880*((off+2879)//2880)
        dims=tuple(int(head['NAXIS'+str(i+1)]) for i in range(int(head['NAXIS'])))
        size=(prod(dims) if dims else 0)*abs(int(head['BITPIX']))//8
        assert head.get('PCOUNT',0)==0
        array=None
        if head.get('XTENSION')=='IMAGE':
            typ={-32:'>f4',32:'>i4'}[head['BITPIX']]
            assert head.get('BZERO',0)==0 and head.get('BSCALE',1)==1
            array=np.frombuffer(raw[off:off+size],typ).reshape(dims[::-1])
        yield head,array
        off+=2880*((size+2879)//2880)


def acquire(args):
    cache,kic,url=args
    raw=fetch(cache,url)
    (p,_),_,(h,mask)=list(fits(gzip.decompress(raw)))
    assert int(p['KEPLERID'])==int(kic)
    module,out,q=map(int,[p['MODULE'],p['OUTPUT'],p['QUARTER']])
    cal=ROOT+f'fpc/prf/kplr{module:02}.{out}_2011265_prf.fits'
    prf=fetch(cache,cal)
    cx,cy=h['CRPIX1'],h['CRPIX2']
    fx=h['CRVAL1P']+cx-h['CRPIX1P']
    fy=h['CRVAL2P']+cy-h['CRPIX2P']
    row,col=np.where((mask&2)!=0)
    xy=np.column_stack((col+1-cx,row+1-cy))
    keep=xy[np.max(abs(xy),axis=1)<=3.75]
    print(kic,q,module,out,len(xy),len(keep),flush=True)
    assert len(keep)>=4 and np.linalg.matrix_rank(np.column_stack((np.ones(len(keep)),keep)))==3
    matrix=np.diag([h['CDELT1'],h['CDELT2']])@np.array([[h['PC1_1'],h['PC1_2']],[h['PC2_1'],h['PC2_2']]])
    record=dict(kic=kic,quarter=q,module=module,output=out,center=[cx,cy],detector=[fx,fy],
                all_selected=len(xy),xy=keep.tolist(),wcs=matrix.tolist(),cal=cal)
    return record,[kic,q,url,hashlib.sha256(raw).hexdigest(),cal,hashlib.sha256(prf).hexdigest()]


def main(cache):
    cache.mkdir(exist_ok=True,parents=True)
    jobs=[]
    for kic in IDS:
        prefix=ROOT+'target_pixel_files/'+kic[:4]+'/'+kic+'/'
        text=urlopen(prefix,timeout=60).read().decode()
        names=sorted(n for n in re.findall(r'href="([^"]+_lpd-targ.fits.gz)"',text) if '2009131105131' not in n)
        jobs.extend((cache,kic,prefix+name) for name in names[:4])
    with ThreadPoolExecutor(3) as pool:
        data=list(pool.map(acquire,jobs))
    assert [a['quarter'] for a,b in data]==[1,2,3,4]*2
    Path('geometry.json').write_text(json.dumps([a for a,b in data],indent=2)+'\n')
    with open('files.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('kic quarter tpf sha256 prf prf_sha256'.split())
        out.writerows(b for a,b in data)


if __name__=='__main__':
    main(Path(sys.argv[1]))
