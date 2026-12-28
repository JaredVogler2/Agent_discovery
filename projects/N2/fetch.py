"""Extract visit-level flow and stage observations with direct channel metadata."""
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError
from hashlib import sha256
import csv,gzip,json,sys,time,io

SITES='06486000 06610000 06813500 06893000 06934500 07010000 07020500 07022000 07032000 07289000 07374000 03611500'.split()
ROOT='https://api.waterdata.usgs.gov/ogcapi/v0/collections/'
COMMON='monitoring_location_id field_visit_id time '
FIELDS={'channel':(COMMON+'measurement_number channel_flow channel_flow_unit measurement_type channel_measurement_type').split(),
        'field':(COMMON+'parameter_code reading_type observing_procedure value unit_of_measure approval_status qualifier vertical_datum measurement_rated').split()}


def get(site,label,folder):
    fields=FIELDS[label]
    query=f'{label}-measurements/items?monitoring_location_id=USGS-{site}&datetime=2000-01-01/2024-12-31&limit=10000&properties='+','.join(fields)+'&f=json'
    url=ROOT+query
    cache=folder/f'{site}-{label}.json'
    if not cache.exists():
        for n in range(3):
            try:
                with urlopen(url,timeout=110) as f:
                    raw=f.read()
                    print(site,label,'quota',f.headers.get('x-ratelimit-remaining'),flush=True)
                assert json.loads(raw)['type']=='FeatureCollection'
                cache.write_bytes(raw)
                break
            except OSError as e:
                print(url,str(e),flush=True)
                if isinstance(e,HTTPError) and 400<=e.code<500:
                    print(e.read()[:300])
                    raise
                if n>=2:raise
                time.sleep((n+1)*3)
    raw=cache.read_bytes()
    doc=json.loads(raw)
    rows=doc['features']
    assert len(rows)==doc['numberReturned'] and len(rows)<10000
    assert not any(x.get('rel')=='next' for x in doc.get('links',[]))
    out=[]
    for row in rows:
        r=row['properties']
        assert r['monitoring_location_id']=='USGS-'+site
        out.append([row['id']]+[str(r[k]) if r[k] is not None else '' for k in fields])
    return [site,label,len(out),url,sha256(raw).hexdigest()],sorted(out)


def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    audits=[]
    sources={k:[] for k in FIELDS}
    for site in SITES:
        for label in FIELDS:
            audit,rows=get(site,label,folder)
            audits.append(audit)
            sources[label].extend(rows)
    for label,data in sources.items():
        s=io.StringIO()
        csv.writer(s,lineterminator='\n').writerows([['id',*FIELDS[label]],*data])
        path=Path(label+'.csv.gz')
        if path.exists():
            assert gzip.decompress(path.read_bytes())==s.getvalue().encode()
        else:
            path.write_bytes(gzip.compress(s.getvalue().encode(),mtime=0))
    with open('sources.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['site','dataset','count','url','sha256'],*audits])


if __name__=='__main__':main(Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/n2data'))
