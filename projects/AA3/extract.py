"""Rebuild GLAMOS lattice overlays in LV95. Archive derived patterns only."""
from grid import emit,tiles,layer,patterns,compress,Counter,np
import sys,hashlib,io,zipfile,urllib.request

YEARS={'dev':(1973,2010),'transfer':(2010,2016)}
GRIDS={'base':(20,10),'fine':(10,5),'shift':(20,0)}
RELEASE={1973:1976,2010:2010,2016:2020}


def polygons(g):
    import shapely as sh
    if g.geom_type in ('Polygon','MultiPolygon'): return g
    return sh.union_all([polygons(x) for x in getattr(g,'geoms',[]) if 'Polygon' in x.geom_type or x.geom_type=='GeometryCollection'])


def load(y):
    import shapefile
    import shapely as sh
    url=f'https://doi.glamos.ch/data/inventory/inventory_sgi{y}_r{RELEASE[y]}.zip'
    with urllib.request.urlopen(url,timeout=90) as f: raw=f.read()
    print(y,url,hashlib.sha256(raw).hexdigest(),flush=True)
    root=f'SGI_{y}'+('_glaciers' if y==2016 else '')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        prj=z.read(root+'.prj')
        assert b'CH1903+_LV95' in prj and b'Meter' in prj
        code=z.read(root+'.cpg').decode().strip()
        src=shapefile.Reader(**{k:io.BytesIO(z.read(root+'.'+k)) for k in ['shp','shx','dbf']},
                             encoding={'65001':'utf-8','1252':'cp1252'}.get(code,code))
    shapes=[None]
    ids={}
    labels={0:0}
    archive=[]
    fixed=blank=0
    for rid,record in enumerate(src.iterShapeRecords(),1):
        val=record.record.as_dict()
        name=str(val['sgi-id' if y==2016 else 'SGI'] or '').strip()
        parent=str(val.get('Parent1973') or '').strip()
        if not name: blank+=1
        key=name or f'blank_{y}_{rid}'
        labels[rid]=ids.setdefault(key,len(ids)+1)
        p=sh.geometry.shape(record.shape.__geo_interface__)
        if not p.is_valid:
            fixed+=1
            p=polygons(sh.make_valid(p))
        if not p.is_empty:
            left,low,right,high=p.bounds
            assert 2e6<left<=right<3e6 and 1e6<low<=high<1.5e6
        sh.prepare(p)
        shapes.append(p)
        archive.append([rid,labels[rid],name,parent,round(p.area,4)])
    print(y,'records ids excess blank repairs',len(archive),len(ids),len(archive)-len(ids),blank,fixed,flush=True)
    return shapes,labels,archive


def generate(tag,stage,A,B):
    step,origin=GRIDS[tag]
    h=40//step
    core=np.s_[h:-h,h:-h]
    f,g=tiles(A[0]),tiles(B[0])
    dist=(0,20,40) if tag=='base' else (0,40)
    data={d:Counter() for d in dist}
    count=[np.zeros(len(M[0]),dtype=np.int64) for M in [A,B]]
    ties=[0,0]
    coord=origin+step*np.arange(-h,4000//step+h)
    for tile in sorted(set(f)|set(g)):
        x,y=[coord+4000*v for v in tile]
        pair=[]
        for j,table in enumerate((f,g)):
            grid,over=layer(table.get(tile,[]),x,y)
            count[j]+=np.bincount(grid[core].ravel(),minlength=len(count[j]))
            ties[j]+=int(over[core].sum())
            pair.append(grid)
        for d in dist: data[d].update(patterns(*pair,d//step,h))
    header='a b L R n interior'
    for d,rows in data.items():
        emit(f'{stage}-{tag}-{d}',header,compress(rows,A[1],B[1]))
        if tag=='base' and d in (0,40):
            emit(f'{stage}-record-{d}',header,compress(rows,range(len(A[0])),range(len(B[0]))))
    print(stage,tag,'overlaps',*ties,flush=True)
    return count


def main(stage):
    a,b=YEARS[stage]
    A,B=load(a),load(b)
    summary=[generate(tag,stage,A,B) for tag in GRIDS]
    for j,(year,release) in enumerate([(a,A),(b,B)]):
        emit(f'{stage}-{year}','record id label parent area_m2 base fine shift',
             [[*r,*[v[j][r[0]] for v in summary]] for r in release[2]])


if __name__=='__main__': main(sys.argv[1])
