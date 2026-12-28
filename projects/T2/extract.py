"""Contains modified Copernicus Sentinel data 2021. Run with GDAL Python bindings."""
import sys,csv,json,hashlib,time
from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from osgeo import gdal

SITES={'valley':('11SKA',275000,3998000,'R070'),'iowa':('15TVG',450400,4661000,'R069'),
       'sierra':('11SLB',313800,4130200,'R070')}
BANDS=['green','red','rededge1','rededge2','rededge3','nir08','swir16','swir22','scl']
ROOT='https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/'

gdal.UseExceptions()
gdal.SetConfigOption('GDAL_DISABLE_READDIR_ON_OPEN','EMPTY_DIR')
gdal.SetConfigOption('GDAL_HTTP_TIMEOUT','60')
gdal.SetConfigOption('GDAL_HTTP_MAX_RETRY','2')


def load(args):
    cache,url,f,x0,y0,size,meta=args
    fn=cache/(f['id']+'-'+url.split('/')[-1]+'.npy')
    if not fn.exists():
        for attempt in range(3):
            try:
                ds=gdal.Open('/vsicurl/'+url)
                expected=(meta[2],meta[0],0,meta[5],0,meta[4])
                assert ds.GetGeoTransform()==expected
                assert int(ds.GetSpatialRef().GetAuthorityCode(None))==f['properties']['proj:epsg']
                crop=ds.GetRasterBand(1).ReadAsArray(x0,y0,size,size)
                assert crop.shape==(size,size)
                np.save(fn,crop)
                break
            except Exception:
                if attempt==2:
                    raise
                time.sleep(2)
    z=np.load(fn,allow_pickle=False)
    return z,hashlib.sha256(z.tobytes()).hexdigest()


def main(cache,site):
    cache.mkdir(parents=True,exist_ok=True)
    tile,cx,cy,orbit=SITES[site]
    arrays=[]; zen=[]
    with open(site+'-sources.csv','w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow('id product url epsg xoff yoff size spacing left top zenith cloud window_hash'.split())
        for day in ['20210720','20210918']:
            id_='S2B_'+tile+'_'+day+'_0_L2A'
            p=cache/(id_+'.json')
            if not p.exists():
                p.write_bytes(urlopen(ROOT+id_,timeout=60).read())
            f=json.loads(p.read_text())
            prop=f['properties']
            assert f['id']==id_ and prop['s2:processing_baseline']=='03.01'
            assert orbit in prop['s2:product_uri'] and prop['eo:cloud_cover']<4
            assert prop['proj:epsg']==32600+int(tile[:2])
            zen.append(90-prop['view:sun_elevation'])
            args=[]
            for band in BANDS:
                a=f['assets'][band]
                transform=a['proj:transform']
                h=10 if band in BANDS[:2] else 20
                assert transform[:2]==[h,0] and transform[3:5]==[0,-h]
                left=transform[2]; top=transform[5]
                if band!='scl':
                    r=a['raster:bands'][0]
                    assert r['scale']==.0001 and r.get('offset',0)==0 and r['nodata']==0
                origin=(left,top)
                if not args and not arrays:
                    base=origin
                assert origin==base
                assert (cx-left)%20==(top-cy)%20==0
                args.append((cache,a['href'],f,(cx-4000-left)//h,(top-cy-4000)//h,8000//h,transform))
            bands=[]
            with ThreadPoolExecutor(3) as pool:
                for i,(z,sha) in enumerate(pool.map(load,args)):
                    _,url,_,x,y,n,T=args[i]
                    writer.writerow([id_,prop['s2:product_uri'],url,prop['proj:epsg'],x,y,n,T[0],
                                     T[2]+T[0]*x,T[5]+T[4]*y,zen[-1],prop['eo:cloud_cover'],sha])
                    if i<2:
                        pieces=z.reshape(400,2,400,2)
                        ok=((pieces>0)&(pieces<=10000)).all((1,3))
                        z=np.where(ok,pieces.sum((1,3)),0)
                    bands.append(z.astype('uint16'))
            arrays.append(np.stack(bands,axis=2))
    np.savez_compressed(site+'.npz',dn=np.stack(arrays),sun_zenith=np.array(zen))


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
